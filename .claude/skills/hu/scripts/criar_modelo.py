# Gera o modelo limpo da HU (layout SIGA 2026) a partir de uma HU real, mantendo cabecalho,
# rodape e estilos e deixando um exemplar de cada bloco com marcador {{...}}.
import sys, copy
import docx
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
src, dst = sys.argv[1], sys.argv[2]
d = docx.Document(src)
body = d.element.body
els = list(body.iterchildren())

def set_text(p, text):
    runs = p.findall(f'{W}r')
    keep = None
    for r in runs:
        if r.find(f'{W}t') is not None:
            keep = r; break
    for r in runs:
        if r is not keep: p.remove(r)
    if keep is None:
        keep = p.makeelement(f'{W}r', {}); p.append(keep)
    for t in keep.findall(f'{W}t'): keep.remove(t)
    for b in keep.findall(f'{W}br'): keep.remove(b)
    t = keep.makeelement(f'{W}t', {}); t.text = text
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve'); keep.append(t)

def cell_text(cell, text):
    ps = cell.findall(f'{W}p')
    for p in ps[1:]: cell.remove(p)
    set_text(ps[0], text)

def trim_table(tbl, keep_rows):
    rows = tbl.findall(f'{W}tr')
    for r in rows[keep_rows:]: tbl.remove(r)
    return tbl

P = lambda i: copy.deepcopy(els[i])
out = []
def para(i, text=None):
    e = P(i)
    if text is not None: set_text(e, text)
    out.append(e); return e

# Historico + dados
out.append(P(0))
h = trim_table(P(1), 2)
for c, v in zip(h.findall(f'{W}tr')[1].findall(f'{W}tc'), ['{{DATA}}', '{{CONTRATO}}', '{{OS}}', '{{DESCRICAO}}', '{{AUTOR}}']):
    cell_text(c, v)
out.append(h); out.append(P(2))
dados = P(3)
vals = ['Sistema: {{SISTEMA}}', 'Módulo: {{MODULO}}', 'Código: {{CODIGO}}', 'Data Emissão: {{DATA_EMISSAO}}',
        'ÁREA: {{AREA}}', 'SUBÁREA: {{SUBAREA}}', 'RESPONSÁVEL DA ÁREA DE NEGÓCIO: {{RESP_NEGOCIO}}', 'RESPONSÁVEL DA STI: {{RESP_STI}}']
cells = [c for r in dados.findall(f'{W}tr') for c in r.findall(f'{W}tc')]
for c, v in zip(cells, vals): cell_text(c, v)
out.append(dados); out.append(P(4))
# Historia
para(5, 'História do Usuário – {{FUNCIONALIDADE}}')
para(6, '{{HU_LINHA}}')
para(9)
# Como demonstrar
para(10, 'Como demonstrar')
para(11, '{{CENARIO_TITULO}}')
g = para(12)  # gherkin: palavras-chave (estilo Forte) + texto, separados por quebra de linha
marc = iter([' {{DADO}}', ' {{QUANDO}}', ' {{ENTAO}}'])
for r in g.findall(f'{W}r'):
    t = r.find(f'{W}t'); rp = r.find(f'{W}rPr')
    forte = rp is not None and rp.find(f'{W}rStyle') is not None
    if t is not None and not forte:
        t.text = next(marc, '')
para(13)
para(46)
# Criterios
para(47, 'Critério de Aceitação')
para(48, '{{CA_TITULO}}')
para(49, '{{CA_ITEM}}')
para(54)
# Prototipos
para(95, 'Protótipos')
img = para(97)
for r in img.findall(f'{W}r'): img.remove(r)
set_text(img, '{{IMAGEM}}')
para(98, '{{LEGENDA}}')
# Descricao de campos
para(103, 'Descrição de Campos')
para(104, 'Campos da Tela')
para(105, '{{BLOCO}}')
t = trim_table(P(106), 2)
for c, v in zip(t.findall(f'{W}tr')[1].findall(f'{W}tc'), ['{{CAMPO}}', 'Sim', 'Sim', 'Texto', '{{OBS}}']): cell_text(c, v)
out.append(t)
para(107)
t = trim_table(P(108), 2)
for c, v in zip(t.findall(f'{W}tr')[1].findall(f'{W}tc'), ['{{ACAO}}', 'Botão', '{{OBS}}']): cell_text(c, v)
out.append(t)
para(120, 'Ações da Tela')
# Regras
para(124, 'Regras de Negócio')
para(125, '{{RN_TITULO}}')
para(128, '{{RN_TEXTO}}')
para(156)
para(157, 'Outras considerações')
para(158, '{{OUTRAS}}')

sect = els[-1]
for e in els[:-1]: body.remove(e)
for e in out: sect.addprevious(e)
cp = d.core_properties
cp.title = 'História do Usuário'; cp.subject = ''; cp.keywords = ''; cp.comments = ''
cp.author = ''; cp.last_modified_by = ''
# remove do pacote as imagens do corpo que deixaram de ser usadas (prototipos da HU de origem)
import re
from lxml import etree
xml = etree.tostring(body, encoding='unicode')
usados = set(re.findall(r'r:embed="([^"]+)"', xml))
part = d.part
for rid, rel in list(part.rels.items()):
    if 'image' in rel.reltype and rid not in usados:
        del part.rels[rid]
d.save(dst)
print('ok', len(out), 'blocos')
