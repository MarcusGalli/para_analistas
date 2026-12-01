"""Converte uma EF (modelo.html da skill especificacao-funcional) em Markdown do GitLab.
Uso: python -I -X utf8 ferramentas/ef_para_gitlab.py <ef.html> <saida.md> <base_url_imagens>
As imagens viram ![legenda](<base_url_imagens>/<nome do arquivo>).
"""
import html, re, sys
from html.parser import HTMLParser

src, out, base = sys.argv[1], sys.argv[2], sys.argv[3].rstrip("/")
s = open(src, encoding="utf-8").read()
s = re.sub(r"(?s)<(style|script|head)[^>]*>.*?</\1>", "", s)


def inline(fragment):
    t = fragment
    t = re.sub(r"(?s)<b>(.*?)</b>", lambda m: "**" + m.group(1).strip() + "**" if m.group(1).strip() else "", t)
    t = re.sub(r"(?s)<i>(.*?)</i>", lambda m: "_" + m.group(1).strip() + "_", t)
    t = re.sub(r"<br\s*/?>", " ", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def items(block, tag="li"):
    return [inline(x) for x in re.findall(rf"(?s)<{tag}[^>]*>(.*?)</{tag}>", block)]


def section(start_pat, end_pat=None):
    m = re.search(start_pat, s)
    if not m:
        return ""
    rest = s[m.end():]
    if end_pat:
        e = re.search(end_pat, rest)
        rest = rest[: e.start()] if e else rest
    return rest


md = []
h1 = inline(re.search(r"(?s)<h1>(.*?)</h1>", s).group(1))
sub = inline(re.search(r"(?s)</h1>\s*<p>(.*?)</p>", s).group(1))
meta_blk = re.search(r'(?s)<div class="meta">(.*?)\n</div>', s).group(1)
meta = re.findall(r"(?s)<div><b>(.*?):</b>(.*?)</div>", meta_blk)
md += [f"> **{h1}**  ", f"> {sub}", ""]
md += ["| | |", "|---|---|"] + [f"| **{inline(k)}** | {inline(v)} |" for k, v in meta] + [""]

como_ler = section(r"<h2>Como ler este documento</h2>", r"<h3>Pronto quando</h3>")
md += ["<details><summary>Como ler este documento</summary>", ""] + [p for p in (inline(x) for x in re.findall(r"(?s)<p>(.*?)</p>", como_ler))] + ["", "</details>", ""]

pronto = section(r"<h3>Pronto quando</h3>", r"<h2 ")
md += ["### Pronto quando", ""] + [f"- [ ] {x}" for x in items(pronto)] + [""]

ficha = inline(re.search(r'(?s)<div class="ficha">(.*?)</div>', s).group(1))
hu = inline(re.search(r'(?s)<div class="hu">(.*?)</div>', s).group(1))
md += ["## Ficha", "", ficha, "", "## História", "", f"> {hu}", ""]

for titulo in ("Objetivo e resultado esperado", "Atores"):
    blk = section(rf"<h3>{titulo}</h3>", r"<h3>|<div")
    md += [f"## {titulo}", "", " ".join(inline(x) for x in re.findall(r"(?s)<p>(.*?)</p>", blk)), ""]

hoje = items(section(r"<h3>Como o sistema está hoje \(AS-IS\)</h3>", r"</ul>") + "</ul>")
depois = items(section(r"<h3>Como deve ficar \(TO-BE\)</h3>", r"</ul>") + "</ul>")
md += ["## Como está hoje (AS-IS) × Como deve ficar (TO-BE)", "", "| # | Hoje (AS-IS) | Deve ficar (TO-BE) |", "|---|---|---|"]
for i in range(max(len(hoje), len(depois))):
    a = hoje[i] if i < len(hoje) else ""
    b = depois[i] if i < len(depois) else ""
    md.append(f"| {i+1} | {a.replace('|','/')} | {b.replace('|','/')} |")
md.append("")

for titulo, nome in (("Regras de negócio", "Regras de negócio"), ("Critérios de aceitação", "Critérios de aceitação")):
    blk = section(rf"<h3>{titulo}</h3>", r"<h3>")
    md += [f"## {nome}", ""]
    for p in re.findall(r"(?s)<p>(.*?)</p>", blk):
        md += [inline(p), ""]

md += ["## Cenários", ""]
for c in re.findall(r'(?s)<div class="cen">(.*?)</div>', s):
    m = re.match(r"(?s)\s*<b>(.*?)</b>(.*?)(<b>Dado</b>.*)", c)
    cab = inline(m.group(1)) + " " + inline(m.group(2))
    passos = re.split(r"(?=<b>(?:Dado|Quando|Então|E)</b>)", m.group(3))
    md += [f"**{cab.strip()}**", "", "```gherkin"] + [inline(p) .replace("**", "") for p in passos if inline(p)] + ["```", ""]

md += ["## Dados para teste", ""] + [f"- {x}" for x in items(section(r"<h3>Dados para teste</h3>", r"</ul>") + "</ul>")] + [""]

at = re.search(r'(?s)<div class="atencao">(.*?)</div>', s)
if at:
    md += ["> [!warning] Atenção"] + [f"> - {x}" for x in items(at.group(1))] + [""]
ab = re.search(r'(?s)<div class="aberto">(.*?)</div>', s)
if ab:
    md += ["> [!note] Em aberto (vale a regra v1 até o setor responder)"] + [f"> {i+1}. {x}" for i, x in enumerate(items(ab.group(1)))] + [""]

figs = re.findall(r'(?s)<figure><img src="([^"]+)"[^>]*><figcaption>(.*?)</figcaption></figure>', s)
if figs:
    md += ["## Telas", ""]
    for srcimg, cap in figs:
        tag = re.search(r'class="tag[^"]*">(.*?)</span>', cap)
        tag = tag.group(1) if tag else ""
        cap_txt = inline(re.sub(r'<span class="tag[^"]*">.*?</span>', "", cap))
        nome = srcimg.split("/")[-1]
        md += [f"**{tag}** — {cap_txt}", "", f"![{cap_txt}]({base}/{nome})", ""]

open(out, "w", encoding="utf-8", newline="\n").write("\n".join(md))
print(out, len("\n".join(md)), "chars;", len(figs), "imagens")
