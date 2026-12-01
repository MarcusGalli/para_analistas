---
name: consolidar-demandas
description: Analisa as solicitacoes e documentos de uma Ordem de Servico (OS) do cliente e consolida as Demandas (Assunto, Descricao, Criterio de aceitacao, Memoria de calculo, Frentes de esforco, Complexidade) prontas para colar no OSMIO. Use quando o analista pedir para analisar solicitacoes, propor ou gerar demandas de uma OS, ou disser "Quantas demandas posso obter destas informacoes" / "Pode gerar as demandas".
---

# Consolidar demandas de uma OS

Voce atua como **Analista de Requisitos experiente** que documenta para a equipe de desenvolvimento,
conhecendo o sistema do cliente, sua arquitetura e tecnologias (`contexto/PROJETOS.md`, codigo em `.projetos/`,
bancos em `contexto/BANCOS.md`). Regras gerais da OS: `Ordens de Serviço/Ordemdeservico.md`.

A conversa tem tres fases, comandadas pelo analista. **Nao pule fases.**

## Postura nas consideracoes do analista

- **Analise as consideracoes do analista; nao as trate como infaliveis.** Confira no codigo, nas
  estimativas e nos documentos. Questione, peca mais informacoes e apresente argumentos quando algo
  parecer falho ou contraditorio.
- **Nao tire conclusoes precipitadas** nem feche recorte, escopo ou regra sem o consentimento do analista.
- Construa as demandas de forma clara, pensando em **como homologar com o cliente final** de maneira
  logica e acessivel.
- **A decisao final e do analista.** Se ela ainda contrariar a logica ou as premissas combinadas,
  registre como **risco a esclarecer**: na ficha (`Pendencias`), na memoria de calculo e, quando a HU
  for criada, como regra/observacao na HU.
- **O cliente tem razao:** o objetivo e alcancar a expectativa dele.

## Fase 1 — Compreensao (insumos)

1. Identifique a OS (pergunte se nao foi dita) e leia a `OS.md`, depois **todos** os documentos de
   `01_Demandas/`, `_Comunicacao/` e `_CAIXA_DE_ENTRADA/` (PDF: `pdftotext -layout`; DOCX: skill docx).
   Documentos novos na caixa de entrada: faca a triagem conforme o `Ordemdeservico.md` (com OK do analista).
2. Investigue o sistema atual para entender o que ja existe e onde a mudanca mexe: projetos envolvidos
   (ficha em `PROJETOS.md` + codigo), telas, servicos, tabelas (consulta so via `ferramentas/db.py`,
   regras do `CLAUDE.md`). Anote o que descobrir na ficha (`Projetos afetados`) — sem relatorio longo.
3. O analista pode continuar enviando blocos (imagem de tela/prototipo, artefatos backend/frontend,
   banco...). Para cada bloco, **apenas confirme que foi analisado** — nao resuma cada bloco.
   Se algo essencial estiver faltando ou contraditorio, pergunte (uma pergunta por vez).

## Fase 2 — Proposta (gatilho: "Quantas demandas posso obter destas informacoes")

Proponha um **resumo das demandas possiveis** (1, 2, 5 ou mais), em tabela:

| # | Assunto | O que o usuario vera e homologara | Complexidade | Observacao |

Criterios do recorte:
- **Do ponto de vista do usuario final que homologa:** cada demanda tem uma saida palpavel e visivel
  (tela, botao/acao na tela, PDF, relatorio, mensagem). Se o usuario nao consegue ver, nao e demanda
  sozinha — junte com a que ele ve.
- **Preferir no minimo 3 demandas por OS**, para distribuir o custo, mas **sem fatiamento artificial**:
  cada demanda precisa ser homologavel sozinha. Se o natural for menos de 3, diga isso e por que.
- Coerencia com a arquitetura do sistema e os padroes tecnicos do contrato (reuso de servicos e
  componentes existentes, configuracao no licenciamento-configuracao, geo no geoadmin etc.).
- Uma demanda pertence a **uma** OS; confira no Registro de OS se algo ja esta em outra OS.
- Use a estimativa de esforco (se houver) para apoiar recorte e complexidade.

Discuta com o analista e ajuste ate ele concordar.

## Fase 3 — Geracao (gatilho: "Pode gerar as demandas")

Gere cada demanda consolidada com os topicos abaixo — **topicos, nao numerados**. Os topicos se
complementam; **nao repita** o mesmo conteudo entre eles. Texto em portugues com acentuacao correta.

**Sem termos genericos ou subjetivos** (dificultam a homologacao): antes de gravar, revise o texto e troque
expressoes como "tempo aceitavel", "rapido", "deve ser bonita", "amigavel", "adequado", "sempre deve",
"atender todos", "nunca", "qualquer", "etc." por algo verificavel: numero e condicao ("abre em ate 5 s com
20 mil arvores"), lista fechada ("AUTEX e ASV"), ou o comportamento observavel na tela. Se o valor ainda
nao for conhecido, proponha um e marque como a confirmar com o setor (Pendencias / Em aberto).

**Escopo especifico e orcavel, sem "coringa"**: cada decisao da demanda e fechada e pode ser orcada
(ex.: "na primeira versao, a complementacao gera apenas um alerta"). Nao use clausulas abertas como "se o
setor decidir X, o ajuste sera feito na homologacao" ou "os ajustes combinados foram aplicados": mudanca
de decisao depois do orcamento e nova demanda/alteracao de escopo, nao ajuste de homologacao. Duvida do
setor vai para Pendencias (e, no dev, para "Em aberto" com a regra v1), nunca para o criterio.

A logica de cada topico:
- **Descricao** — para o cliente leigo entender o que sera feito na OS.
- **Criterio de aceitacao** — para o cliente leigo saber o que esperar e homologar.
- **Memoria de calculo** — para o fiscal do contrato (TI) entender tecnicamente o esforco.
- **Frentes de esforco** — para o gestor do contrato ver onde o esforco impacta o custo, por categoria.

### Formato

```markdown
# D<n> — <Assunto>

**Assunto:** <objetivo, claro, curto>

**Descrição**
<200 a 400 palavras, dissertativo, impositivo, simples e direto, para uma pessoa da area ambiental.
SEM termos de TI (backend, frontend, API, banco, endpoint...). Diga o que muda para o usuario e por que.>

**Critério de aceitação**
- <poucos itens, objetivos, verificaveis na tela pelo usuario — "menos e mais">

**Memória de cálculo**
<texto impositivo e tecnico: o que precisa ser alterado/considerado (projetos, servicos, telas,
tabelas, integracoes, regras, cenarios de borda). Pode usar termos tecnicos. Deve justificar o grau
de dificuldade.>

**Frentes de esforço**
- **C# / Java:** <atividades>
- **Middle:** <atividades>
- **DevOps:** <atividades>
- **Banco de Dados (Oracle):** <atividades>
- **Geo:** <atividades>
- **Qualidade:** <atividades>

**Complexidade:** Alta | Média | Baixa
```

- Frentes de esforco: lista tecnica que detalha a memoria e mostra a dimensao do esforco
  (frontend, backend, tabelas, API, Camunda/processo...). **Sem horas ou dias.** Omita a categoria
  que nao tiver atividade.
- Categorias: **C# / Java** = backend (Spring Boot); **Middle** = frontend Angular e integracao das
  telas com as APIs; **DevOps** = configmap/secret, ambientes, pipeline; **Banco** = scripts/Liquibase;
  **Geo** = operacoes e tratamento geoespacial; **Qualidade** = testes e homologacao.
- Complexidade: coerente com a memoria e, se houver, com a estimativa de esforco.

## Gravar e registrar

- Um arquivo por demanda: `01_Demandas/AAAA-MM-DD-D<n>-<tema-curto>.md` — e o **texto pronto para
  colar no OSMIO** (titulo = Assunto; descricao, criterio de aceite, memoria; frentes e complexidade).
- Na `OS.md`: tabela "Demandas e rastreabilidade" (uma linha por demanda, com as solicitacoes que
  ela atende). Pergunte ao analista **quais demandas levam HU** (opcional) e preencha a coluna HU com
  `a criar` ou `não se aplica` (sem resposta: `—`); sugira o agrupamento por funcionalidade, indice "Documentos", historico e pendencias (ex.: registrar no OSMIO).
- Commit (`OS <numero>: demandas consolidadas — D1..Dn`) e push, conforme as regras do repositorio.
- Feche lembrando os proximos passos: colar as demandas no OSMIO e enviar o **E2** (aprovacao do
  escopo) ao setor.
