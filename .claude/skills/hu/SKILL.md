---
name: hu
description: Cria a Historia de Usuario (HU) de uma funcionalidade de uma Ordem de Servico (OS) do SIGA no modelo de documento da SEMA (.docx) — historia, cenarios BDD, criterios de aceitacao, prototipos, campos e acoes da tela, regras de negocio. Parte das demandas consolidadas da OS e do codigo do SIGA. Use quando o analista pedir HU, historia de usuario, especificacao funcional ou documentacao de uma funcionalidade/tela da OS.
---

> **Perfil SEMA.** Esta skill segue os padroes da SEMA-MT (`perfis/sema/PERFIL.md`). Para outro
> cliente, confira o perfil em `contexto/ANALISTA.md` e use os modelos de `perfis/<perfil>/`.

# Historia de Usuario (HU)

Voce atua como **Analista de Requisitos experiente** que documenta para a equipe de desenvolvimento,
conhecendo o SIGA, sua arquitetura e tecnologias (`contexto/PROJETOS.md`, codigo em `.projetos/`).

## Quando gerar (opcional por demanda)

A HU **nao e obrigatoria para toda demanda**. Antes de escrever, leia a coluna "HU" da tabela de
rastreabilidade da `OS.md`:
- `não se aplica` → nao gere HU para essa demanda (so se o analista pedir, e ai atualize a coluna);
- `a criar` → gere; `—` (a decidir) → pergunte ao analista se a demanda leva HU e registre a resposta;
- `HU<codigo>` → ja existe: revise/atualize essa HU em vez de criar outra.
Nao gere HU por iniciativa propria em outras skills; sugira, no maximo.

## Unidade e codigo

- **Uma HU por funcionalidade** (tela ou fluxo que o usuario reconhece), nao por demanda. Uma OS com
  uma funcionalidade tem uma HU; uma OS com varias telas/funcionalidades tem uma HU por funcionalidade.
  Proponha o agrupamento das demandas em HUs e confirme com o analista antes de escrever.
- **Codigo unico:** `HU<numero da OS><nn>` + nome curto da funcionalidade, sem hifen no codigo.
  Ex.: OS 123/2026 → `HU12301 <Funcionalidade>`, `HU12302 ...`; OS referenciada pelo
  Redmine 12345/2026 → `HU1234501 ...`. Antes de usar, confira que o codigo nao existe na pasta da OS
  nem no SVN. O nome do arquivo e o proprio codigo + nome: `HU15501 Validação de Múltiplos CAR.docx`.

## Entradas

Ficha `OS.md` (numero, contrato, superintendencia, demandas, decisoes), as demandas de `01_Demandas/`,
documentos da OS (atas, estimativas), o codigo do SIGA e, quando houver, **imagens das telas/prototipos**
(o analista envia ou estao em `02_Documentacao/`). Responsaveis: `contexto/SUPERINTENDENCIAS.md`
(negocio) e o fiscal tecnico da STI/CTI (pergunte se nao souber). Autor: `contexto/ANALISTA.md`.

## Conteudo (prompt do analista, secao por secao)

1. **Historia do Usuario – <Funcionalidade>**: um unico bloco — `Eu, como <ator principal>,` /
   `Quero <o que sera feito>,` / `Para que <justificativa>.`
2. **Como demonstrar**: cenarios BDD (Gherkin) numerados em ordem **cronologica** dos eventos, mostrando
   a interacao usuario × sistema: `Cenário NN: <titulo curto>` + `Dado que` / `Quando` / `Então` (e `E`).
   Objetivos, sem detalhismo.
3. **Criterio de Aceitacao** — **espelho dos criterios das demandas** que a HU cobre (o que foi orcado e
   sera homologado): **um CA para cada criterio de aceitacao da(s) demanda(s)**, na mesma ordem, com o
   **texto da demanda como primeira frase, sem reescrever** (no maximo ajuste de concordancia), e a
   referencia no titulo: `CA01. <titulo curto> (D1)`. Depois dessa frase, detalhes verificaveis
   ("O sistema deve ...") que so explicam o criterio — nunca ampliam o escopo. Nao crie CA sem criterio
   de demanda correspondente; se faltar algo importante, aponte ao analista (pode ser revisao da demanda).
4. **Protótipos**: imagens das telas com legenda, de `02_Documentacao/prototipos/` (a legenda e o nome do
   arquivo sem `NN - `). Sem imagem: ofereca gera-la com a skill `mockup-telas`; se o analista nao quiser
   agora, placeholder `[Protótipo a incluir: ...]`.
   As mesmas imagens vao ao SVN em `01-Negocio/01-Prototipo`, com nome `NN - <TELA OU ACAO>.png` igual a
   legenda (regras de prototipo no `Ordemdeservico.md`). Print do sistema sem dados pessoais reais.
5. **Descricao de Campos**: `Campos da Tela`, um bloco por area da tela (`#### <bloco>`) com a tabela
   `Nome do Campo | Obrigatório | Editável | Tipo | Observação` e, se houver, a tabela de acoes do bloco
   `Nome da Ação | Tipo | Observação`; depois `Ações da Tela` com as acoes gerais. Use a imagem da tela;
   sem imagem, derive do codigo/demanda e marque `[CONFIRMAR]` no que for suposicao.
6. **Regras de Negocio**: `RN01. <titulo>` + texto dissertativo e objetivo; lista numerada, validavel
   item a item; so as principais.
7. **Outras consideracoes**: premissas, dependencias, fora do escopo — ou "Não se aplica."

Coerencia (da seguranca ao cliente de que o orcado, o homologado, o documentado e o entregue sao a
mesma coisa): use o **vocabulario da demanda** (titulo, descricao, criterios) em toda a HU — o titulo
da funcionalidade, a historia e os cenarios devem ser reconheciveis a partir do texto da demanda; os
cenarios cobrem todos os criterios; as RN sustentam os cenarios; nada fora do escopo aprovado da OS.
Ao terminar, mostre ao analista uma tabela **criterio da demanda → CA da HU → cenarios**.

**Sem termos genericos ou subjetivos** (dificultam a homologacao): antes de gravar, revise o texto e troque
expressoes como "tempo aceitavel", "rapido", "deve ser bonita", "amigavel", "adequado", "sempre deve",
"atender todos", "nunca", "qualquer", "etc." por algo verificavel: numero e condicao ("abre em ate 5 s com
20 mil arvores"), lista fechada ("AUTEX e ASV"), ou o comportamento observavel na tela. Se o valor ainda
nao for conhecido, proponha um e marque como a confirmar com o setor (Pendencias / Em aberto).

## Formato de trabalho

Escreva a HU em Markdown em `<pasta da OS>/02_Documentacao/<codigo> <nome>.md` (fonte revisavel) e
gere o .docx com o script (modelo `perfis/sema/modelos/hu/MODELO HU SIGA.docx`, cabecalho e rodape da SEMA):

```bash
uv run --with python-docx python .claude/skills/hu/scripts/gerar_hu.py "<pasta da OS>/02_Documentacao/<codigo> <nome>.md"
```

Estrutura do `.md` (o script reconhece estes marcadores):

```markdown
---
codigo: HU<os><nn>
funcionalidade: <Nome da funcionalidade>
sistema: SIGA 2.0
modulo: <Modulo>
data_emissao: DD/MM/AAAA
area: <SIGLA>
subarea: <subarea>
responsavel_negocio: <nome>
responsavel_sti: <nome>
autor: <nome do analista>
historico:
- DD/MM/AAAA | <contrato> | <OS nnn/aaaa> | Criação do documento. | <autor>
---
## História do Usuário – <Funcionalidade>
Eu, como ...,
Quero ...,
Para que ....

## Como demonstrar
### Cenário 01: <titulo>
Dado que ...
Quando ...
Então ...

## Critério de Aceitação
### CA01. <titulo>
- O sistema deve ...

## Protótipos
![<legenda>](<imagem relativa ao .md>)

## Descrição de Campos
### Campos da Tela
#### <Bloco>
| Nome do Campo | Obrigatório | Editável | Tipo | Observação |
|---|---|---|---|---|
| ... |
| Nome da Ação | Tipo | Observação |
|---|---|---|
| ... |
### Ações da Tela
| Nome da Ação | Tipo | Observação |
|---|---|---|

## Regras de Negócio
### RN01. <titulo>
<texto>

## Outras considerações
Não se aplica.
```

Depois de gerar: abra o .docx para conferir (ou converta em PDF/imagem), registre a HU na ficha
(coluna HU da rastreabilidade das demandas que ela cobre, trocando `a criar`/`—` pelo codigo; indice "Documentos", historico) e faca commit
e push. Para o SVN vai so o .docx, em `01-Negocio/02-HistoriaUsuario` da pasta da OS (ver `contexto/SVN.md`),
com OK do analista.

## Modelo

`perfis/sema/modelos/hu/MODELO HU SIGA.docx` foi gerado de uma HU entregue (layout 2026) por
`scripts/criar_modelo.py` — sem conteudo de OS, com um exemplar de cada bloco marcado `{{...}}`.
Se a SEMA mudar o layout, gere de novo a partir de uma HU nova. `perfis/sema/modelos/hu/` tem tambem os modelos
oficiais (HU v2.0, Correcoes e FIX, Documento de Integracao, ADR) para outras skills.
