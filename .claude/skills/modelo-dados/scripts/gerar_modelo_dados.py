"""Gera o Modelo de Dados de uma OS (um HTML navegavel e autocontido) e o script de comentarios.

Uso:
  python gerar_modelo_dados.py <spec.json> <catalogo1.csv> [<catalogo2.csv> ...] --saida <pasta> [--revisao]

- spec.json: OS, versao, tabelas documentadas (lista, ou {"schema": X, "todas": true} para o schema inteiro),
  descricoes propostas quando nao ha COMMENT no banco, tabelas vizinhas e referencias logicas
  (ver modelo-spec.json). Com --revisao, marca as propostas (versao so para o analista; nunca entregar).
- catalogoN.csv: saida de `db.py <apelido> -f catalogo.sql --csv` (separador ';'), um por schema.

Escala: ate DER_COMPLETO tabelas, um diagrama unico com as colunas; ate DER_RESUMIDO, um diagrama geral so
com os nomes; acima disso, sem diagrama geral. Com mais de DER_COMPLETO tabelas, cada tabela ganha o
diagrama dos relacionamentos diretos (pais e filhas) na secao 2, e as entidades ficam recolhiveis, com indice
e busca.

Gera na pasta de saida:
  OS<nnn> Modelo de Dados — <tema> (OS <nnn>-<aaaa>).html   (ou "... - REVISAO.html" com --revisao)
  NN-DOCUMENTAR_BANCO-DE-DADOS-OS<nnn>.sql   (so se houver descricao proposta sem COMMENT no banco)
"""
import argparse, csv, html, json, math
from pathlib import Path

E = html.escape
DER_COMPLETO = 12      # ate aqui: diagrama geral com colunas
DER_RESUMIDO = 40      # ate aqui: diagrama geral so com nomes
MAX_VIZ = 8            # pais/filhas mostrados no diagrama de cada tabela
MAX_COL_DER = 14       # colunas mostradas na caixa da tabela no diagrama de cada tabela


def ler_catalogo(arquivos):
    tabs = {}
    for arq in arquivos:
        with open(arq, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f, delimiter=";"):
                k = f"{r['OWNER']}.{r['TABLE_NAME']}"
                t = tabs.setdefault(k, {"schema": r["OWNER"], "nome": r["TABLE_NAME"],
                                        "tipo": r.get("OBJ_TYPE") or "TABELA",
                                        "comentario": r["TAB_COMMENT"] or "", "colunas": []})
                t["colunas"].append(r)
    return tabs


def tipo(c):
    t = c["DATA_TYPE"]
    if t in ("VARCHAR2", "NVARCHAR2", "CHAR", "NCHAR"):
        return f"{t}({c['CHAR_LENGTH'] or c['DATA_LENGTH']})"
    if t == "NUMBER" and c["DATA_PRECISION"]:
        s = c["DATA_SCALE"]
        return f"NUMBER({c['DATA_PRECISION']}{',' + s if s and s != '0' else ''})"
    return t


def sql_str(s):
    return "'" + s.replace("'", "''") + "'"


W, LH, HH, GX, GY, M = 290, 18, 34, 90, 22, 16


def caixa(no, x, y, h, w=W):
    out = [f'<g class="der-no {no["classe"]}"><a href="#{E(no["ancora"])}">'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>'
           f'<rect class="der-cab" x="{x}" y="{y}" width="{w}" height="{HH}" rx="6"/>'
           f'<text class="der-tit" x="{x + 10}" y="{y + 15}">{E(no["titulo"])}</text>'
           f'<text class="der-sch" x="{x + 10}" y="{y + 28}">{E(no["schema"])}</text>']
    for i, (txt, dest) in enumerate(no["linhas"]):
        out.append(f'<text class="der-col{" dest" if dest else ""}" x="{x + 10}" '
                   f'y="{y + HH + LH * i + 15}">{E(txt)}</text>')
    out.append("</a></g>")
    return "".join(out)


def aresta(x1, y1, x2, y2, logica):
    dx = max(40, abs(x1 - x2) / 2) * (-1 if x2 < x1 else 1)
    cls = "der-aresta logica" if logica else "der-aresta"
    return (f'<path class="{cls}" d="M{x1},{y1} C{x1 + dx},{y1} {x2 - dx},{y2} {x2},{y2}" '
            f'marker-end="url(#seta)"/>')


def svg(larg, alt, corpo, rotulo):
    return (f'<svg class="der" viewBox="0 0 {larg} {alt}" width="{larg}" role="img" aria-label="{E(rotulo)}">'
            '<defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="der-seta"/></marker></defs>'
            + "".join(corpo) + "</svg>")


def der_geral(nos, arestas):
    """Diagrama geral em camadas (pais a esquerda). Camada alta demais quebra em mais colunas."""
    pais = {n: set() for n in nos}
    for f, _, p, _ in arestas:
        if p in nos and f in nos and p != f:
            pais[f].add(p)
    nivel = {}

    def niv(n, vis=()):
        if n in nivel:
            return nivel[n]
        if n in vis:
            return 0
        nivel[n] = 0 if not pais[n] else 1 + max(niv(p, vis + (n,)) for p in pais[n])
        return nivel[n]

    for n in nos:
        niv(n)
    alturas = {n: HH + LH * len(nos[n]["linhas"]) + (8 if nos[n]["linhas"] else 0) for n in nos}
    lim = max(700, max(alturas.values()) + 2 * M)
    pos, col, alt_total = {}, 0, 0
    for lv in sorted(set(nivel.values())):
        y = M
        for n in sorted((n for n in nos if nivel[n] == lv), key=lambda n: nos[n]["titulo"]):
            if y + alturas[n] > lim and y > M:
                col, y = col + 1, M
            pos[n] = (M + col * (W + GX), y, alturas[n])
            y += alturas[n] + GY
            alt_total = max(alt_total, y)
        col += 1
    larg = M * 2 + col * W + (col - 1) * GX
    corpo = []
    for f, li, p, logica in arestas:
        if f in pos and p in pos and f != p:
            fx, fy, _ = pos[f]
            px, py, _ = pos[p]
            y1 = fy + (HH + LH * li + LH / 2 + 2 if nos[f]["linhas"] else HH / 2)
            x1, x2 = (fx, px + W) if px + W <= fx else (fx + W, px)
            corpo.append(aresta(x1, y1, x2, py + HH / 2, logica))
    corpo += [caixa(nos[n], *pos[n]) for n in pos]
    return svg(larg, alt_total, corpo, "Diagrama entidade-relacionamento")


def der_tabela(no, pais_, filhas, total_pais, total_filhas):
    """Relacionamentos diretos de uma tabela: pais (FKs que ela tem) a esquerda, filhas a direita."""
    w2 = 250
    h = HH + LH * len(no["linhas"]) + 8
    col_esq = M
    xc = M + (w2 + GX if pais_ or total_pais else 0)
    x_dir = xc + W + GX
    corpo, alt = [], h + 2 * M

    def lista(itens, total, x):
        nonlocal alt
        y, centros = M, []
        for it in itens:
            corpo.append(caixa(it, x, y, HH, w2))
            centros.append(y + HH / 2)
            y += HH + 10
        if total > len(itens):
            corpo.append(f'<text class="der-sch" x="{x + 10}" y="{y + 12}">+ {total - len(itens)} outras</text>')
            y += 22
        alt = max(alt, y + M)
        return centros

    cp = lista([p for p, _, _ in pais_], total_pais, col_esq)
    for (p, li, logica), yc in zip(pais_, cp):
        corpo.insert(0, aresta(xc, M + HH + LH * li + LH / 2 + 2, col_esq + w2, yc, logica))
    cf = lista([f for f, _ in filhas], total_filhas, x_dir)
    for (f, logica), yc in zip(filhas, cf):
        corpo.insert(0, aresta(x_dir, yc, xc + W, M + HH / 2, logica))
    corpo.append(caixa(no, xc, M, h))
    larg = (x_dir + w2 + M) if filhas or total_filhas else xc + W + M
    return svg(larg, alt, corpo, f"Relacionamentos de {no['titulo']}")


CSS = """
:root{--bg:#fbfaf7;--fg:#1f1e1c;--mut:#6b6862;--lin:#e2ded6;--card:#fff;--ac:#1d5c8f;--viz:#f3f1ec;--warn:#9b2c2c;--warn-bg:#fbe9e9;--tag:#ececf0;--tagf:#5a5a66}
@media (prefers-color-scheme:dark){:root{--bg:#191816;--fg:#ecebe7;--mut:#a5a19a;--lin:#3a3833;--card:#22211e;--ac:#7db4e0;--viz:#2a2925;--warn:#f0a0a0;--warn-bg:#3d2020;--tag:#2e2e36;--tagf:#b9b9c6}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 system-ui,"Segoe UI",Roboto,sans-serif}
.pg{max-width:1100px;margin:0 auto;padding:28px 16px 60px}
h1{font-size:1.65rem;margin:.2rem 0 .3rem;font-weight:650}h2{font-size:1.2rem;margin:2.2rem 0 .7rem;padding-bottom:.3rem;border-bottom:1px solid var(--lin)}
h3{font-size:1.02rem;margin:0;display:inline}.sub{color:var(--mut);margin:0}a{color:var(--ac)}
.meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:8px 18px;margin:16px 0;padding:14px 16px;background:var(--card);border:1px solid var(--lin);border-radius:8px}
.meta div span{display:block;color:var(--mut);font-size:.78rem;text-transform:uppercase;letter-spacing:.04em}
nav.toc{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.9rem;margin:10px 0 0}
table{border-collapse:collapse;width:100%;font-size:.88rem}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--lin);vertical-align:top}
th{color:var(--mut);font-weight:600;font-size:.78rem;text-transform:uppercase;letter-spacing:.03em}
.rol{overflow-x:auto}.mono{font-family:ui-monospace,Consolas,monospace;font-size:.84rem}
.sel{display:inline-block;border-radius:99px;padding:0 9px;font-size:.76rem;font-weight:600;white-space:nowrap;background:var(--tag);color:var(--tagf)}
.s-proposta{background:var(--warn-bg);color:var(--warn)}
.ferr{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:6px 0 12px;position:sticky;top:0;background:var(--bg);padding:8px 0;z-index:2}
.ferr input{font:inherit;flex:1 1 240px;min-width:0;padding:6px 10px;border:1px solid var(--lin);border-radius:8px;background:var(--card);color:var(--fg)}
.ferr button{font:inherit;font-size:.85rem;border:1px solid var(--lin);background:var(--card);color:var(--fg);border-radius:99px;padding:4px 12px;cursor:pointer}
.ferr .cont{color:var(--mut);font-size:.85rem}
.indice{columns:3 220px;column-gap:24px;font-size:.84rem;margin:0 0 8px;padding:12px 16px;background:var(--card);border:1px solid var(--lin);border-radius:8px}
.indice a{display:block;break-inside:avoid;font-family:ui-monospace,Consolas,monospace;font-size:.8rem;padding:1px 0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.indice h4{margin:.2rem 0 .3rem;font-size:.78rem;color:var(--mut);text-transform:uppercase;letter-spacing:.04em;break-after:avoid}
details.ent{background:var(--card);border:1px solid var(--lin);border-radius:8px;margin:10px 0}
details.ent>summary{cursor:pointer;padding:12px 16px;list-style:none;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
details.ent>summary::-webkit-details-marker{display:none}
details.ent>summary::before{content:"▸";color:var(--mut);width:1em}details.ent[open]>summary::before{content:"▾"}
details.ent .resumo{color:var(--mut);font-size:.85rem;flex:1 1 300px;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
details.ent[open] .resumo{display:none}.corpo{padding:0 16px 14px}.sch{color:var(--mut);font-size:.85rem}
.corpo p{margin:.2rem 0 .7rem}.chave{font-size:.75rem;color:var(--mut);font-weight:600}
.derbox{overflow-x:auto;background:var(--card);border:1px solid var(--lin);border-radius:8px;padding:8px;margin:0 0 10px}
.der{max-width:none;height:auto;display:block}.der rect{fill:var(--card);stroke:var(--lin);stroke-width:1.2}
.der .os rect{stroke:var(--ac);stroke-width:1.6}.der .os .der-cab{fill:var(--ac)}.der .os .der-tit,.der .os .der-sch{fill:#fff}
.der .viz .der-cab{fill:var(--viz)}.der .viz rect{stroke-dasharray:4 3}.der-tit{font:600 12px system-ui;fill:var(--fg)}
.der-sch{font:10px system-ui;fill:var(--mut)}.der-col{font:11px ui-monospace,Consolas,monospace;fill:var(--mut)}.der-col.dest{fill:var(--fg);font-weight:600}
.der-aresta{fill:none;stroke:var(--mut);stroke-width:1.3}.der-aresta.logica{stroke-dasharray:5 4}.der-seta{fill:var(--mut)}
.leg{font-size:.82rem;color:var(--mut);margin:.5rem 0}.aviso{background:var(--warn-bg);color:var(--warn);border-radius:8px;padding:10px 14px;font-size:.9rem}
footer{margin-top:40px;color:var(--mut);font-size:.8rem}
@media print{body{background:#fff}.ferr,nav.toc,.indice{display:none}details.ent,.meta{break-inside:avoid;border-color:#ccc}h2{break-after:avoid}}
"""

JS = """
(function(){
  const ents=[...document.querySelectorAll('details.ent')], busca=document.getElementById('busca'),
        cont=document.getElementById('cont'), idx=[...document.querySelectorAll('.indice a')];
  function filtrar(){
    const q=(busca&&busca.value||'').trim().toLowerCase(); let n=0;
    ents.forEach(e=>{const ok=!q||e.dataset.busca.includes(q); e.hidden=!ok; if(ok)n++;});
    idx.forEach(a=>{a.hidden=!!q&&!a.dataset.busca.includes(q);});
    if(cont) cont.textContent=n+' de '+ents.length;
  }
  if(busca) busca.addEventListener('input',filtrar);
  document.querySelectorAll('[data-abrir]').forEach(b=>b.addEventListener('click',()=>{
    const v=b.dataset.abrir==='1'; ents.forEach(e=>{if(!e.hidden)e.open=v;});}));
  function abrirAlvo(){const id=decodeURIComponent(location.hash.slice(1)); const e=id&&document.getElementById(id);
    if(e&&e.tagName==='DETAILS'){e.hidden=false;e.open=true;e.scrollIntoView();}}
  window.addEventListener('hashchange',abrirAlvo); abrirAlvo();
  window.addEventListener('beforeprint',()=>ents.forEach(e=>{e.hidden=false;e.open=true;}));
  filtrar();
})();
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("catalogos", nargs="+")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--revisao", action="store_true",
                    help="marca as descricoes propostas (sem COMMENT no banco); so para revisao do analista, nunca na entrega")
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    cat = ler_catalogo(a.catalogos)
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)

    # tabelas pedidas: lista explicita ou {"schema": X, "todas": true}
    pedidas = []
    for t in spec["tabelas"]:
        if t.get("todas"):
            pedidas += [{"schema": c["schema"], "nome": c["nome"]} for k, c in sorted(cat.items())
                        if c["schema"] == t["schema"]]
        else:
            pedidas.append(t)
    extra = {f"{t['schema']}.{t['nome']}": t for t in spec["tabelas"] if not t.get("todas")}
    logicas = {r["de"]: r["para"] for r in spec.get("referencias_logicas", [])}

    tabs, avisos, comentarios, vistos = [], [], [], set()
    for t in pedidas:
        k = f"{t['schema']}.{t['nome']}"
        if k in vistos:
            continue
        vistos.add(k)
        if k not in cat:
            avisos.append(f"{k} nao esta no catalogo (rodou o catalogo.sql nesse schema?)")
            continue
        t = {**t, **extra.get(k, {})}
        c = cat[k]
        desc_t = c["comentario"] or t.get("descricao", "")
        prop_t = not c["comentario"] and bool(t.get("descricao"))
        if prop_t:
            comentarios.append(f"COMMENT ON TABLE {k} IS {sql_str(t['descricao'])};")
        cols = []
        for col in c["colunas"]:
            info = t.get("colunas", {}).get(col["COLUMN_NAME"], {})
            d = col["COL_COMMENT"] or info.get("descricao", "")
            prop = not col["COL_COMMENT"] and bool(info.get("descricao"))
            if prop:
                comentarios.append(f"COMMENT ON COLUMN {k}.{col['COLUMN_NAME']} IS {sql_str(info['descricao'])};")
            cols.append({**col, "tipo": tipo(col), "desc": d, "prop": prop and a.revisao, "fk": col["FK"] or "",
                         "logica": logicas.get(f"{k}.{col['COLUMN_NAME']}", "")})
        tabs.append({"schema": t["schema"], "nome": t["nome"], "tipo": c["tipo"], "chave": k, "desc": desc_t,
                     "prop": prop_t and a.revisao, "cols": cols})
    doc = {t["chave"] for t in tabs}

    # relacionamentos (FK e referencias logicas), vizinhas = destinos fora do documento
    rel = []   # (filho, idx_coluna, pai, logica)
    for t in tabs:
        for i, x in enumerate(t["cols"]):
            for alvo, logica in ((x["fk"], False), (x["logica"], True)):
                if alvo:
                    rel.append((t["chave"], i, alvo.rsplit(".", 1)[0], logica))
    viz = {f"{v['schema']}.{v['nome']}": v for v in spec.get("vizinhas", [])}
    for _, _, p, _ in rel:
        if p not in doc and p not in viz:
            s, n = p.split(".", 1)
            viz[p] = {"schema": s, "nome": n}

    def no_de(k, completo):
        if k in doc:
            t = next(x for x in tabs if x["chave"] == k)
            linhas = []
            if completo:
                chaves = [x for x in t["cols"] if x["PK"] or x["fk"] or x["logica"]]
                outras = [x for x in t["cols"] if x not in chaves]
                mostrar = (chaves + outras)[:MAX_COL_DER] if len(t["cols"]) > MAX_COL_DER else t["cols"]
                for x in mostrar:
                    linhas.append((("PK " if x["PK"] else "FK " if x["fk"] or x["logica"] else "   ")
                                   + x["COLUMN_NAME"], bool(x["PK"] or x["fk"] or x["logica"])))
                if len(t["cols"]) > len(mostrar):
                    linhas.append((f"   + {len(t['cols']) - len(mostrar)} colunas", False))
            return {"titulo": t["nome"] + (" (view)" if t["tipo"] == "VIEW" else ""), "schema": t["schema"],
                    "classe": "os", "ancora": k, "linhas": linhas, "mostradas": linhas}
        v = viz.get(k) or {"schema": k.split(".")[0], "nome": k.split(".", 1)[1]}
        return {"titulo": v["nome"], "schema": v["schema"], "classe": "viz", "ancora": "viz-" + k, "linhas": []}

    n = len(tabs)
    if n <= DER_COMPLETO:
        nos = {k: no_de(k, True) for k in doc | {p for _, _, p, _ in rel}}
        # indice da coluna dentro da caixa (pode ter sido reordenada)
        ares = []
        for f, i, p, lg in rel:
            nome_col = next(x for x in tabs if x["chave"] == f)["cols"][i]["COLUMN_NAME"]
            li = next((j for j, (txt, _) in enumerate(nos[f]["linhas"]) if txt.endswith(" " + nome_col)), 0)
            ares.append((f, li, p, lg))
        der_html = f'<div class="derbox">{der_geral(nos, ares)}</div>'
        leg_extra = "Clique numa tabela para ir ao dicionário."
    elif n <= DER_RESUMIDO:
        nos = {k: no_de(k, False) for k in doc | {p for _, _, p, _ in rel}}
        der_html = f'<div class="derbox">{der_geral(nos, rel)}</div>'
        leg_extra = ("Visão geral só com os nomes; as colunas e os relacionamentos de cada tabela estão no "
                     "diagrama próprio dela, na seção 2.")
    else:
        der_html = ""
        leg_extra = (f"Com {n} tabelas, um diagrama único fica ilegível: cada tabela tem o diagrama dos seus "
                     "relacionamentos diretos (tabelas de que depende e tabelas que dependem dela), na seção 2.")

    os_n, ano = spec["os"]["numero"], spec["os"]["ano"]
    nome = f"OS{os_n} Modelo de Dados — {spec['tema']} (OS {os_n}-{ano})"
    n_tab = sum(1 for t in tabs if t["tipo"] != "VIEW")
    n_view = n - n_tab
    h = [f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" '
         f'content="width=device-width,initial-scale=1"><title>{E(nome)}</title><style>{CSS}</style></head><body><div class="pg">']
    h.append(f'<p class="sub">Modelo de Dados da Ordem de Serviço</p><h1>{E(spec["tema"])}</h1>')
    meta = [("Ordem de Serviço", f"{os_n}/{ano}"), ("Versão", spec["versao"]),
            ("Schemas", ", ".join(sorted({t["schema"] for t in tabs}))),
            ("Objetos", f"{n_tab} tabela{'s' if n_tab != 1 else ''}"
                        + (f", {n_view} view{'s' if n_view != 1 else ''}" if n_view else "")),
            ("Banco", spec.get("banco", "Oracle")), ("Gerado em", spec["data"])]
    h.append('<div class="meta">' + "".join(f"<div><span>{E(a_)}</span>{E(b)}</div>" for a_, b in meta if b) + "</div>")
    h.append('<nav class="toc"><a href="#der">1. Diagrama</a><a href="#entidades">2. Entidades e dicionário</a>'
             '<a href="#vizinhas">3. Tabelas relacionadas</a><a href="#scripts">4. Scripts</a></nav>')
    if a.revisao:
        h.append('<p class="aviso" style="margin-top:16px">VERSÃO DE REVISÃO — não entregar. Descrições marcadas '
                 '<span class="sel s-proposta">proposta</span> ainda não existem como COMMENT no banco e entram no '
                 'script de documentação.</p>')

    h.append('<h2 id="der">1. Diagrama entidade-relacionamento</h2>'
             '<p class="leg">Em azul, as tabelas documentadas; tracejadas, as tabelas relacionadas de fora deste '
             f'documento. Seta cheia: FK no banco. Seta tracejada: referência lógica, sem FK. {leg_extra}</p>'
             + der_html)

    # filhas de cada tabela documentada (para o diagrama por tabela)
    filhas = {k: [] for k in doc}
    for f, _, p, lg in rel:
        if p in filhas and f != p:
            filhas[p].append((f, lg))

    grande = n > DER_COMPLETO
    h.append('<h2 id="entidades">2. Entidades e dicionário de dados</h2>')
    if grande:
        h.append('<div class="ferr"><input id="busca" type="search" placeholder="Buscar tabela, coluna ou descrição" '
                 'aria-label="Buscar"><button data-abrir="1">Expandir todas</button>'
                 '<button data-abrir="0">Recolher todas</button><span class="cont" id="cont"></span></div>')
        h.append('<nav class="indice" aria-label="Índice de tabelas">')
        for sch in sorted({t["schema"] for t in tabs}):
            h.append(f'<h4>{E(sch)}</h4>')
            for t in tabs:
                if t["schema"] == sch:
                    bus = (t["nome"] + " " + t["desc"]).lower()
                    h.append(f'<a href="#{E(t["chave"])}" data-busca="{E(bus)}" title="{E(t["desc"])}">'
                             f'{E(t["nome"])}{" (view)" if t["tipo"] == "VIEW" else ""}</a>')
        h.append('</nav>')
    for t in tabs:
        bus = " ".join([t["nome"], t["desc"]] + [x["COLUMN_NAME"] + " " + x["desc"] for x in t["cols"]]).lower()
        h.append(f'<details class="ent" id="{E(t["chave"])}" data-busca="{E(bus)}"{"" if grande else " open"}>'
                 f'<summary><h3 class="mono">{E(t["nome"])}</h3>'
                 + ('<span class="sel">view</span>' if t["tipo"] == "VIEW" else "")
                 + f'<span class="sch">{E(t["schema"])} · {len(t["cols"])} colunas</span>'
                 f'<span class="resumo">{E(t["desc"])}</span></summary><div class="corpo">'
                 f'<p>{E(t["desc"]) or "<i>a descrever</i>"}'
                 + (' <span class="sel s-proposta">proposta</span>' if t["prop"] else "") + "</p>")
        if grande:
            k = t["chave"]
            ps, vistos_p = [], set()
            for f, i, p, lg in rel:
                if f == k and p != k and p not in vistos_p:
                    vistos_p.add(p)
                    ps.append((p, i, lg))
            fs = list(dict.fromkeys(filhas.get(k, [])))
            if ps or fs:
                cen = no_de(k, True)
                pais_ = []
                for p, i, lg in ps[:MAX_VIZ]:
                    col = t["cols"][i]["COLUMN_NAME"]
                    li = next((j for j, (txt, _) in enumerate(cen["linhas"]) if txt.endswith(" " + col)), 0)
                    pais_.append((no_de(p, False), li, lg))
                fil = [(no_de(f, False), lg) for f, lg in fs[:MAX_VIZ]]
                h.append(f'<div class="derbox">{der_tabela(cen, pais_, fil, len(ps), len(fs))}</div>')
        h.append('<div class="rol"><table><thead><tr><th>Coluna</th><th>Tipo</th><th>Obrig.</th><th>Chave</th>'
                 '<th>Descrição</th></tr></thead><tbody>')
        for x in t["cols"]:
            chave = []
            if x["PK"]:
                chave.append("PK")
            if x["fk"]:
                alvo = x["fk"].split(".", 1)[1] if x["fk"].startswith(t["schema"] + ".") else x["fk"]
                chave.append("FK → " + alvo)
            if x["logica"]:
                chave.append("ref. lógica → " + x["logica"])
            h.append(f'<tr><td class="mono">{E(x["COLUMN_NAME"])}</td><td class="mono">{E(x["tipo"])}</td>'
                     f'<td>{"Sim" if x["NULLABLE"] == "N" else "Não"}</td><td class="chave">{"<br>".join(E(c) for c in chave)}</td>'
                     f'<td>{E(x["desc"]) or "<i>a descrever</i>"}'
                     + (' <span class="sel s-proposta">proposta</span>' if x["prop"] else "") + "</td></tr>")
        h.append("</tbody></table></div></div></details>")

    h.append('<h2 id="vizinhas">3. Tabelas relacionadas</h2>')
    if viz:
        h.append('<div class="rol"><table><thead><tr><th>Tabela</th><th>Schema</th><th>Descrição</th></tr></thead><tbody>')
        for k, v in sorted(viz.items()):
            d = (cat.get(k) or {}).get("comentario") or v.get("descricao", "")
            h.append(f'<tr id="viz-{E(k)}"><td class="mono">{E(v["nome"])}</td><td>{E(v["schema"])}</td><td>{E(d)}</td></tr>')
        h.append("</tbody></table></div>")
    else:
        h.append('<p class="sub">As tabelas documentadas não dependem de tabelas fora deste documento.</p>')

    nn = spec.get("numero_script_doc", "99")
    arq_doc = f"{nn}-DOCUMENTAR_BANCO-DE-DADOS-OS{os_n}.sql"
    scripts = list(spec.get("scripts", []))
    if comentarios:
        scripts.append({"arquivo": arq_doc, "descricao": "Comentários (COMMENT ON) das tabelas e colunas documentadas"})
    h.append('<h2 id="scripts">4. Scripts relacionados</h2><p class="sub">Em <span class="mono">03-BancoDados/02 - ScriptSQL</span>.</p>'
             '<div class="rol"><table><thead><tr><th>Arquivo</th><th>Conteúdo</th></tr></thead><tbody>')
    for s in scripts:
        h.append(f'<tr><td class="mono">{E(s["arquivo"])}</td><td>{E(s["descricao"])}</td></tr>')
    h.append("</tbody></table></div>")
    h.append(f'<footer>{E(nome)} · gerado a partir do catálogo do banco de dados e das Histórias de Usuário '
             f'da OS.</footer></div><script>{JS}</script></body></html>')
    arq_html = saida / (f"{nome} - REVISAO.html" if a.revisao else f"{nome}.html")
    arq_html.write_text("\n".join(h), encoding="utf-8")

    if comentarios:
        objs = sorted(doc)
        filtro = " OR ".join(f"(owner = '{k.split('.')[0]}' AND table_name = '{k.split('.')[1]}')" for k in objs)
        if len(objs) > 50:  # muitas tabelas: confere por schema
            filtro = "owner IN (" + ", ".join(f"'{s}'" for s in sorted({k.split('.')[0] for k in objs})) + ")"
        conf = ("SELECT owner, table_name, column_name, comments FROM all_col_comments\n WHERE " + filtro +
                "\nUNION ALL\nSELECT owner, table_name, '(tabela)', comments FROM all_tab_comments\n WHERE " + filtro +
                "\nORDER BY 1, 2, 3;")
        rollback = [ln.split(" IS ", 1)[0] + " IS '';" for ln in comentarios]
        cab = [f"-- Documentacao do banco de dados (COMMENT ON) — OS {os_n}/{ano} — {spec['tema']}",
               "-- Descricoes coerentes com as Historias de Usuario (HU). Apenas comentarios: nao altera estrutura nem dados.",
               "-- Schema proprietario explicito em todos os objetos.", "",
               "-- Conferencia ANTES (os comentarios abaixo devem estar vazios):", conf, ""]
        rod = ["", "-- Conferencia DEPOIS:", conf, "",
               "-- Rollback (volta aos comentarios vazios, como estavam):"] + ["-- " + r for r in rollback]
        (saida / arq_doc).write_text("\n".join(cab + comentarios + rod) + "\n", encoding="utf-8")
    kb = arq_html.stat().st_size // 1024
    print(f"html: {arq_html} ({kb} KB; {n_tab} tabelas, {n_view} views, {len(rel)} relacionamentos)")
    print("comentarios:", len(comentarios), "->", arq_doc if comentarios else "nenhum")
    for x in avisos:
        print("AVISO:", x)


if __name__ == "__main__":
    main()
