---
name: situacao-os
description: Diz onde esta uma Ordem de Servico (OS) do cliente — etapa e marco, portoes cumpridos e pendentes com a evidencia, o que esta travando, ha quanto tempo, e o proximo passo (de quem). Confere a ficha OS.md, os arquivos da pasta e o Gmail (rascunhos, enviados e respostas). Sem numero de OS, monta o painel de todas as OS do Registro. Use quando o analista perguntar "como esta a OS X", "qual o proximo passo", "o que falta", "situacao das OS" ou pedir um painel.
---

# Situacao da OS

So **le e informa**. Nao altera ficha, Gmail, OSMIO ou Redmine sem o analista pedir; se descobrir
algo novo (ex.: o E2 foi enviado, chegou a aprovacao), **proponha** atualizar a ficha.

Fontes, nesta ordem:
1. `Ordens de Serviço/Ordemdeservico.md` — ciclo de vida (etapas, marcos, portoes); Registro de OS em `Ordens de Serviço/REGISTRO.md`.
2. `Ordens de Serviço/<pasta>/OS.md` — campos, etapa › marco, pendencias `- [ ]`, documentos, historico.
3. Arquivos da pasta (`01_Demandas/`, `_Comunicacao/`, ...) — evidencias que existem de fato.
4. **Gmail** (conta de trabalho, conector do Gmail; so leitura):
   - rascunhos: `list_drafts` / `search_threads` com `in:draft` e palavras do assunto;
   - enviados: `in:sent` + palavras do assunto (ex.: `subject:(escopo 123/2026)`);
   - respostas: `from:<responsavel do setor>` ou o assunto, `newer_than:` a data do envio.
   Busque por palavras-chave curtas (numero da OS, "escopo", "orçamento", "homologação").
   - **Redmine pelo Gmail:** o Redmine do cliente avisa toda mudanca por e-mail
     (`from:redmine@sema.mt.gov.br`, assunto `[<projeto> - <tipo> #<numero>] <titulo>`; o corpo diz o
     que mudou, quem mudou e a "Situação"). Busque `from:redmine@sema.mt.gov.br "#<redmine da OS>"`
     para o chamado da OS e suas subtarefas, sem abrir o Redmine.
   - **So contam os Redmines ligados a OS:** as Tarefas de Homologacao (subtarefas do Redmine da OS) e as
     Tarefas Operacionais relacionadas a ele (numeros na ficha). Outros chamados do mesmo projeto ou
     setor (ex.: operacionais do dia a dia da SURH) sao internos do setor e nao entram na situacao da OS.
5. OSMIO / Redmine na tela: so se o analista pedir ou se o Gmail/ficha nao tiverem o dado (navegador, login dele).

Confira tambem a **coerencia da ficha**: pendencia `- [ ]` que ja foi feita (ex.: demandas ja
cadastradas no OSMIO), etapa/marco que nao bate com as evidencias. Aponte na resposta.

## Portoes a conferir (por etapa do analista)

A etapa e a do ciclo do `Ordemdeservico.md` (visao do analista), nao o status do OSMIO nem a situacao do
Redmine. Use tambem o bloco **Portao** da ficha (`[x]`, `[ ]`, `N/A`).

| Etapa | Portao | Evidencia esperada |
|---|---|---|
| Planejamento | Solicitacoes no OSMIO e planilha do setor atualizadas | ficha (rastreabilidade) |
| Planejamento | Demandas consolidadas no OSMIO | `01_Demandas/*-D<n>-*.md` + campo `OSMIO` |
| Planejamento | Numero definitivo antes do E2 | campos `Numero` e `Redmine da OS` da ficha |
| Planejamento | Escopo aprovado (R3) | E2 enviado (Gmail) **e** R3 (resposta positiva do setor) em `_Comunicacao/` |
| Preparacao Tecnica | Tarefas de homologacao (Paralisado, atribuidas ao analista) | subtarefas do Redmine da OS (ficha) |
| Preparacao Tecnica | EF por demanda; HU e prototipos das demandas que exigem | `03_Desenvolvimento/EFnn-Dn-*`, coluna HU |
| Preparacao Tecnica | Orcamento aprovado pelo fiscal (R4) | e-mail arquivado + data na ficha |
| Execucao | Modelo de Dados (tabelas novas/alteradas; skill `modelo-dados`), `COMMENT ON` nos scripts, script de versionamento | `02_Documentacao/`, scripts |
| Execucao | Teste interno das demandas (skill `teste-demandas`), entrega no SVN, operacionais de homologacao (ConfigMap/Secret, Scripts, Deploy), instalacao conferida, E5 | SVN, lista de implantacao, e-mail |
| Homologacao | Todas as tarefas "Homologado" ou "Homologado com Ressalvas" (ou R6 do cliente) | Redmine / e-mail |
| Conclusao | Operacionais de producao encerradas | Redmine (lista de implantacao) |

**Impedimento** (regra no `Ordemdeservico.md`): se o campo `Impedimento` da ficha nao for `—`, a OS
esta impedida em qualquer etapa. Mostre-o **antes** dos portoes: motivo, desde quando, quem determinou
e o que remove. Procure no Gmail a evidencia de remocao (resposta de quem determinou) e, se achar,
proponha remover o impedimento e retomar da etapa › marco registrada. E-mail novo que suspenda a OS
(fiscal, setor, diretoria) tambem e divergencia: proponha registrar o impedimento.

Lembre as regras do caminho: **numero definitivo antes do E2**; **tarefas de homologacao so depois do
escopo aprovado**; **desenvolvimento antes do R4 e risco assumido pelo analista** (exige a EF e fica no
campo `Riscos assumidos`); **nada vai ao SVN antes da entrega** (fim da Execucao, com o E5).

## Resposta (uma OS)

1. **Uma linha:** `OS <numero> — <titulo>: <Etapa> › <marco>`, e o que trava, em palavras simples.
   Impedida: comece com `IMPEDIDA (<motivo>, desde dd/mm)` e diga o que o analista esta fazendo para remover.
2. **Tabela de portoes** da etapa atual e da proxima: portao | situacao (cumprido / pendente /
   bloqueado) | evidencia ou o que falta.
3. **Proximo passo** — o que, **de quem** (analista, setor, cliente, financeiro, CTI) e desde quando.
   Destaque esperas longas (ex.: rascunho do E2 ha 3 dias sem envio; resposta do setor ha 7 dias).
4. **Pode adiantar** — itens que nao dependem do bloqueio.
5. **Pendencias abertas** da ficha, agrupadas (decisoes de negocio, tecnicas, administrativas).
6. Divergencias encontradas (ficha x Gmail x pasta) e a proposta de atualizacao da ficha.

## Painel (sem numero de OS)

Uma tabela com todas as OS do Registro: numero | titulo | superintendencia | etapa › marco |
o que trava | de quem | desde. Ordene pelas que esperam acao do analista primeiro. OS impedida
mostra `IMPEDIDA` antes da etapa, com "de quem" = quem pode remover. OS "Planejada"
aparece no fim. Depois da tabela, no maximo 3 linhas com os alertas mais importantes.

No painel, busque tambem `from:redmine@sema.mt.gov.br "Ordem de Serviço Nº" newer_than:7d`: chamados
de OS **novos** (incluída) do cliente trazem o numero definitivo — compare com as OS temporarias e
planejadas do Registro (mesma superintendencia e tema) e aponte o provavel numero de cada uma.

## Painel publicado (artifact)

Se `contexto/ANALISTA.md` tiver o link de um **Painel das OS** publicado, ele **nao e ao vivo**: os
dados sao arquivos fixos e so mudam quando o Claude os sobe de novo. Atualize o painel sempre que
montar o painel no chat e tambem quando criar uma OS ou mudar a etapa/marco de uma (sem pedir; e
leitura da ficha, nao gravacao em sistema do cliente).

1. `Artifact` `read` do link e `ArtifactData` `list` da colecao `datasets`: cada dataset diz o arquivo
   (`source.url` = `/_blob/<id>`). Leia os arquivos atuais (`Artifact` `read` com `path` = o id) para
   manter o mesmo formato de linha (campos e valores, ex.: `ok` / `aguardando` / `pendente`).
2. Gere os novos JSON a partir das fichas e do Gmail (uma linha por OS do Registro; pendencias abertas
   resumidas, com `com_quem`).
3. Suba cada arquivo como asset (`Artifact` `publish` com `url`, `asset: true`) e grave, num unico
   `ArtifactData` `batch` com `if_version`, o `source` novo (`kind: "file"`, `name`, `url`) e
   `updated: {at, by}` de cada dataset. Nao mude a pagina (`files/index.html`) sem o analista pedir.
4. Diga ao analista o que mudou no painel (OS novas, etapas alteradas).
