# Gera a HU (.docx) no layout SIGA a partir de um Markdown, usando o modelo com marcadores {{...}}.
# Uso: uv run --with python-docx python gerar_hu.py <hu.md> [saida.docx]
# Cada bloco do .md e montado copiando o exemplar correspondente do modelo (mesma formatacao).
import copy, io, re, sys
from pathlib import Path

import docx
from docx.shared import Cm

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS = '{http://www.w3.org/XML/1998/namespace}space'
RAIZ = Path(__file__).resolve().parents[4]
MODELO = RAIZ / 'perfis' / 'sema' / 'modelos' / 'hu' / 'MODELO HU SIGA.docx'
GHERKIN = ('Dado que', 'Dado', 'Quando', 'Então', 'E ', 'Mas ')


def ler_md(caminho):
    texto = io.open(caminho, encoding='utf-8').read()
    meta, hist = {}, []
    m = re.match(r'^---\n(.*?)\n---\n', texto, re.S)
    if m:
        for linha in m.group(1).splitlines():
            if linha.strip().startswith('- '):
                hist.append([c.strip() for c in linha.strip()[2:].split('|')])
            elif ':' in linha:
                k, v = linha.split(':', 1)
                meta[k.strip().lower()] = v.strip()
        texto = texto[m.end():]
    return meta, hist, texto


def set_text(p, text, bold=None):
    """Troca o texto do paragrafo mantendo a formatacao da primeira run com texto."""
    runs = p.findall(f'{W}r')
    base = next((r for r in runs if r.find(f'{W}t') is not None), runs[0] if runs else None)
    for r in runs:
        p.remove(r)
    r = copy.deepcopy(base) if base is not None else p.makeelement(f'{W}r', {})
    for c in list(r):
        if c.tag != f'{W}rPr':
            r.remove(c)
    p.append(r)
    linhas = text.split('\n')
    for i, ln in enumerate(linhas):
        if i:
            r.append(r.makeelement(f'{W}br', {}))
        t = r.makeelement(f'{W}t', {})
        t.text = ln
        t.set(XS, 'preserve')
        r.append(t)
    if bold is not None:
        rpr = r.find(f'{W}rPr')
        if rpr is None:
            rpr = r.makeelement(f'{W}rPr', {})
            r.insert(0, rpr)
        for b in rpr.findall(f'{W}b'):
            rpr.remove(b)
        if bold:
            rpr.append(rpr.makeelement(f'{W}b', {}))
    return p


def texto(e):
    # itertext() repete o texto nos elementos do python-docx; ler direto os w:t
    return ''.join(t.text or '' for t in e.iter(f'{W}t'))


def cell_text(cell, text):
    ps = cell.findall(f'{W}p')
    for p in ps[1:]:
        cell.remove(p)
    set_text(ps[0], text.replace('<br>', '\n').replace('**', ''))


class Gerador:
    def __init__(self, modelo):
        self.doc = docx.Document(str(modelo))
        self.body = self.doc.element.body
        els = [e for e in self.body.iterchildren() if not e.tag.endswith('sectPr')]
        self.sect = self.body.find(f'{W}sectPr')
        txt = texto
        achar = lambda marca: next(e for e in els if marca in txt(e))
        tabelas = [e for e in els if e.tag == f'{W}tbl']
        self.p = {
            'hist': tabelas[0], 'dados': tabelas[1],
            'h2num': achar('Como demonstrar'), 'hu': achar('{{HU_LINHA}}'),
            'cen_t': achar('{{CENARIO_TITULO}}'), 'gherkin': achar('{{DADO}}'),
            'ca_t': achar('{{CA_TITULO}}'), 'ca_i': achar('{{CA_ITEM}}'),
            'img': achar('{{IMAGEM}}'), 'leg': achar('{{LEGENDA}}'),
            'h2': achar('Campos da Tela'), 'h3': achar('{{BLOCO}}'),
            'campos': next(t for t in tabelas if 'Nome do Campo' in txt(t)),
            'acoes': next(t for t in tabelas if 'Nome da Ação' in txt(t)),
            'rn_t': achar('{{RN_TITULO}}'), 'rn_x': achar('{{RN_TEXTO}}'),
            'outras': achar('{{OUTRAS}}'),
        }
        i = els.index(self.p['h2num'])
        self.p['branco'] = els[i - 1]                      # Normal vazio antes de cada secao
        self.p['branco_cen'] = els[els.index(self.p['gherkin']) + 1]
        self.p['branco_ns'] = els[els.index(self.p['ca_i']) + 1]
        self.topo = els[:els.index(self.p['dados']) + 2]   # titulo, historico, dados e o vazio seguinte
        self.resto = els[len(self.topo):]
        self.saida = []
        self.ultimo = None

    def novo(self, chave, texto=None, bold=None):
        self.ultimo = chave
        e = copy.deepcopy(self.p[chave])
        if texto is not None:
            set_text(e, texto, bold)
        self.saida.append(e)
        return e

    def gherkin(self, linhas):
        e = copy.deepcopy(self.p['gherkin'])
        runs = e.findall(f'{W}r')
        forte = next(r for r in runs if r.find(f'{W}rPr/{W}rStyle') is not None)
        normal = next(r for r in runs if r.find(f'{W}t') is not None and r.find(f'{W}rPr/{W}rStyle') is None)
        for r in runs:
            e.remove(r)

        def run(base, texto=None, quebra=False):
            r = copy.deepcopy(base)
            for c in list(r):
                if c.tag != f'{W}rPr':
                    r.remove(c)
            if quebra:
                r.append(r.makeelement(f'{W}br', {}))
            else:
                t = r.makeelement(f'{W}t', {})
                t.text = texto
                t.set(XS, 'preserve')
                r.append(t)
            e.append(r)

        for i, ln in enumerate(linhas):
            if i:
                run(normal, quebra=True)
            kw = next((k for k in GHERKIN if ln.startswith(k)), None)
            if kw:
                run(forte, kw.strip())
                run(normal, ' ' + ln[len(kw):].strip())
            else:
                run(normal, ln)
        self.saida.append(e)

    def tabela(self, linhas):
        cab = [c.strip() for c in linhas[0].strip('|').split('|')]
        dados = [[c.strip() for c in l.strip('|').split('|')] for l in linhas[2:]]
        proto = self.p['campos'] if cab[0].lower().startswith('nome do campo') else self.p['acoes']
        t = copy.deepcopy(proto)
        trs = t.findall(f'{W}tr')
        linha_proto = trs[1]
        for tr in trs[1:]:
            t.remove(tr)
        for valores in dados:
            tr = copy.deepcopy(linha_proto)
            for tc, v in zip(tr.findall(f'{W}tc'), valores):
                cell_text(tc, v)
            t.append(tr)
        self.saida.append(t)

    def imagem(self, legenda, arquivo, base):
        e = copy.deepcopy(self.p['img'])
        caminho = (base / arquivo) if arquivo else None
        if caminho and caminho.exists():
            for r in e.findall(f'{W}r'):
                e.remove(r)
            self.saida.append(e)
            from docx.text.paragraph import Paragraph
            img = Paragraph(e, self.doc._body).add_run().add_picture(str(caminho), width=Cm(17))
            if img.height > Cm(15):  # telas altas: cabe na pagina junto com a legenda
                img.width, img.height = int(img.width * Cm(15) / img.height), Cm(15)
        else:
            set_text(e, f'[Protótipo a incluir: {legenda}]')
            self.saida.append(e)
        self.novo('leg', legenda, bold=True)

    def cabecalho(self, meta, hist):
        t = self.p['hist']
        trs = t.findall(f'{W}tr')
        proto = trs[1]
        for tr in trs[1:]:
            t.remove(tr)
        for h in hist:
            tr = copy.deepcopy(proto)
            for tc, v in zip(tr.findall(f'{W}tc'), h + [''] * 5):
                cell_text(tc, v)
            t.append(tr)
        campos = {'{{SISTEMA}}': 'sistema', '{{MODULO}}': 'modulo', '{{CODIGO}}': 'codigo',
                  '{{DATA_EMISSAO}}': 'data_emissao', '{{AREA}}': 'area', '{{SUBAREA}}': 'subarea',
                  '{{RESP_NEGOCIO}}': 'responsavel_negocio', '{{RESP_STI}}': 'responsavel_sti'}
        for tc in self.p['dados'].iter(f'{W}tc'):
            txt = texto(tc)
            for marca, chave in campos.items():
                if marca in txt:
                    cell_text(tc, txt.replace(marca, meta.get(chave, '')).strip())

    def corpo(self, texto, base):
        secao = None
        linhas = texto.splitlines()
        i = 0
        cen = []

        def fecha_cenario():
            if cen:
                self.gherkin(cen)
                self.novo('branco_cen')
                cen.clear()

        while i < len(linhas):
            ln = linhas[i].rstrip()
            s = ln.strip()
            if s.startswith('## '):
                fecha_cenario()
                if self.saida:
                    self.novo('branco')
                titulo = s[3:].strip()
                self.novo('h2num', titulo)
                low = titulo.lower()
                secao = ('hu' if low.startswith('história') else 'cen' if 'demonstrar' in low else
                         'ca' if low.startswith('crit') else 'proto' if low.startswith('prot') else
                         'campos' if 'campos' in low else 'rn' if low.startswith('regras') else 'outras')
            elif s.startswith('#### '):
                self.novo('h3', s[5:].strip())
            elif s.startswith('### '):
                fecha_cenario()
                titulo = s[4:].strip()
                if secao == 'cen':
                    self.novo('cen_t', titulo)
                elif secao == 'ca':
                    if self.ultimo == 'ca_i':
                        self.novo('branco_ns')
                    self.novo('ca_t', titulo, bold=True)
                elif secao == 'rn':
                    self.novo('rn_t', titulo, bold=True)
                else:
                    self.novo('h2', titulo)
            elif s.startswith('|'):
                bloco = []
                while i < len(linhas) and linhas[i].strip().startswith('|'):
                    bloco.append(linhas[i].strip())
                    i += 1
                # tabelas grudadas (campos + acoes do bloco): nova tabela a cada linha seguida de |---|
                sep = lambda l: set(l.replace('|', '').strip()) <= set('-: ')
                inicios = [k for k in range(len(bloco)) if k + 1 < len(bloco) and sep(bloco[k + 1])]
                for a, b in zip(inicios, inicios[1:] + [len(bloco)]):
                    self.tabela(bloco[a:b])
                    self.novo('branco')
                continue
            elif s.startswith('!['):
                m = re.match(r'!\[(.*?)\]\((.*?)\)', s)
                self.imagem(m.group(1), m.group(2), base)
            elif not s:
                fecha_cenario()
            else:
                txt = s[2:].strip() if s.startswith('- ') else s
                if secao == 'cen':
                    cen.append(txt)
                elif secao == 'ca':
                    self.novo('ca_i', txt)
                elif secao == 'rn':
                    self.novo('rn_x', txt)
                elif secao == 'outras':
                    self.novo('outras', txt)
                else:
                    self.novo('hu', txt)
            i += 1
        fecha_cenario()

    def salvar(self, meta, destino):
        for e in self.resto:
            self.body.remove(e)
        for e in self.saida:
            self.sect.addprevious(e)
        cp = self.doc.core_properties
        cp.title = f"{meta.get('codigo', '')} {meta.get('funcionalidade', '')}".strip()
        cp.author = meta.get('autor', '')
        cp.last_modified_by = meta.get('autor', '')
        self.doc.save(destino)


def main():
    md = Path(sys.argv[1]).resolve()
    meta, hist, texto = ler_md(md)
    destino = Path(sys.argv[2]) if len(sys.argv) > 2 else md.with_suffix('.docx')
    g = Gerador(MODELO)
    g.cabecalho(meta, hist)
    g.corpo(texto, md.parent)
    g.salvar(meta, destino)
    print(destino)


if __name__ == '__main__':
    main()
