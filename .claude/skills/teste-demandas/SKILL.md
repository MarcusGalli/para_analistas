---
name: teste-demandas
description: Testa uma ou mais demandas de uma Ordem de Servico (OS) contra os criterios de aceite — (1) pelo codigo-fonte, conferindo se os commits da branch da OS atendem a demanda, e/ou (2) operando o sistema no navegador, no ambiente indicado — e gera um relatorio simples de sucesso ou falha por criterio. Base generica, personalizada por cada analista em contexto/TESTES.md. Use quando o analista pedir teste da demanda, teste interno, conferir a branch ou o codigo da OS, testar no sistema, teste de aceite ou regressao.
---

# Teste das demandas

Base generica. **Cada analista personaliza o teste** para si e para o seu projeto:

1. **Instrucoes do pedido** (o que o analista disser ao pedir o teste) — valem mais;
2. **`contexto/TESTES.md`** — instrucoes fixas do analista (base da comparacao, navegador, ambiente padrao,
   onde gravar o relatorio, roteiros, perfis, massa de dados). Se nao existir, crie a partir de
   `modelos/TESTES.md` e preencha com o analista;
3. **Esta skill** — o padrao, quando nada acima disser o contrario.

O que nao estiver definido em nenhum dos tres, pergunte (e ofereca gravar a resposta em `TESTES.md`).

O analista escolhe **quais demandas** (uma ou mais) e **qual tipo**: `codigo`, `operacao` ou `ambos`.
Sem tipo informado, pergunte.

## Fontes

- **Criterios de aceite:** os da demanda; se houver HU, os CA dela (espelho dos criterios). Numere (C1, C2...)
  e teste todos, na ordem.
- **Projetos e branch, ambientes e usuarios:** onde `TESTES.md` indicar. Faltando, pergunte e registre.

## Tipo 1 — codigo-fonte

1. Atualize o clone do projeto (`git fetch origin`) sem trocar a branch local nem alterar arquivos: leia por
   `origin/<branch>`. Nada de commit, push, merge ou checkout.
2. Compare com a **base definida em `TESTES.md`** (padrao: a branch de producao):
   `git log --no-merges origin/<base>..origin/<branch>` e `git diff origin/<base>...origin/<branch>`.
3. Para cada criterio, procure no diff o que o implementa e classifique: **Atendido** (cite `arquivo:linha`
   e commit), **Parcial** (diga o que falta) ou **Nao encontrado**.
4. Anote o que esta **fora do escopo** (mudanca que nenhum criterio pede) e riscos visiveis, alem dos
   pontos de atencao do `TESTES.md`.
5. Limite: leitura estatica, nao compila nem roda testes. "Atendido" no codigo nao garante que funciona.

## Tipo 2 — operacao do sistema

Regras fixas (nao mudam com a personalizacao):
- **Login e do analista. Nunca digite senha nem leia `.secrets/`.** Na tela de login, pare e peca ao
  analista para entrar; continue quando ele avisar.
- **Producao: so consulta.** Gravar dados de teste nos outros ambientes: liste o lote e peca o OK antes.
- **Sem dados pessoais reais** em prints e relatorio (use massa de teste ou mascare).
- Envio de arquivo nao fornecido, desenho em mapa, assinatura e captcha ficam com o analista: marque
  "Nao testado" e diga por que.
- Evite clicar no que abre dialogo do navegador (confirmar/excluir): pode travar a automacao. Avise antes.

Passos:
1. Abra o ambiente no navegador indicado em `TESTES.md` e confira a versao instalada.
2. Para cada criterio, monte o roteiro (pre-condicao, passos, esperado) a partir do criterio, da HU e das
   instrucoes do analista; execute; guarde o print do resultado; compare com o esperado.
3. Classifique: **Sucesso**, **Falha** (obtido x esperado) ou **Nao testado** (motivo). Problema do
   ambiente (fora do ar, sem permissao, versao nao instalada) e "Nao testado — ambiente", nao falha.

## Rodadas e historico

Cada execucao e uma **rodada** (`R01`, `R02`...), numerada por OS. Registre **data e hora** do inicio e, para
cada projeto, a **branch e o commit** testados (`git rev-parse --short origin/<branch>`); no tipo `operacao`,
o ambiente e a versao instalada. Sem branch e commit a rodada nao se compara com a anterior.

- **Historico da OS:** `HISTORICO.md` na pasta de testes indicada em `TESTES.md`, a partir de
  `modelos/historico.md`. Duas partes:
  - **Rodadas:** uma linha por rodada (data e hora, tipo, demandas, `projeto: branch @ commit`, ambiente,
    placar, link do relatorio);
  - **Evolucao por demanda:** uma tabela por demanda, uma linha por criterio e **uma coluna por rodada**, mais a
    "Situacao atual". Assim se le, criterio a criterio, o que passou, o que regrediu e o que continua falhando.
- Nunca apague nem reescreva rodadas antigas; a nova entra a direita. Demanda nao testada na rodada fica com
  `—`. Criterio que **regrediu** (passava e deixou de passar) e destacado na Situacao atual.
- Nova rodada da mesma demanda: compare com a ultima e diga no relatorio o que mudou (commits novos desde a
  rodada anterior: `git log <commit anterior>..<commit atual>`).

## Inconformidades

Toda Falha, Parcial ou Nao encontrado vira uma **inconformidade** registrada na OS, ligada a demanda, ao
criterio e a rodada em que apareceu, e atualizada a cada rodada (corrigida, persiste, reaberta).

- **Identificador: `INC-<nn>-<demanda>`**, sequencial **por demanda**, com o codigo da demanda como na ficha
  (ex.: `INC-01-D08`, `INC-02-D08`; na D03 recomeca em `INC-01-D03`). O codigo e sempre por demanda, mesmo
  quando o teste cobre varias.
- O numero e permanente: inconformidade corrigida nao libera o numero; se o problema voltar, reabra a mesma.
  Problema novo, mesmo parecido, recebe o proximo numero da demanda.
- Cite o identificador no relatorio, na Situacao atual do `HISTORICO.md` e nas pendencias da ficha.

### Situacao do PBI (o PBI so avanca)

- O teste comeca quando o dev passa o PBI para `ado::Em Teste`.
- Passou em todos os criterios e nao ha INC aberta: o analista marca o PBI `ado::Concluído` (pronto para a
  entrega).
- Achou inconformidade: o PBI **continua `ado::Em Teste`** (nunca volta) e ganha a Task INC abaixo. Depois que
  todas as INC dele estiverem concluidas e o reteste passar, o PBI vai a `ado::Concluído`.

### Registro (incidentes e bugs, para o developer corrigir)

**Interna:** nunca vai ao cliente nem ao Redmine. Cada inconformidade e uma **Task no GitLab** da empresa,
ligada ao PBI da demanda testada (a EF), conforme `contexto/GITLAB.md`:

- titulo `INC-<nn>-<Dnn> - <problema em poucas palavras>`; labels `type::Task` + situacao `ado::`; na
  milestone da OS; link `relates_to` com o PBI;
- a descricao e o texto do developer (abaixo), a partir de `modelos/inconformidade.md`, citando o criterio
  (`CAnn-Dn`) e a rodada de abertura; prints como uploads do projeto;
- **situacao pelas labels:** aberta = `ado::Não Iniciado`; o dev passa por `ado::Em Desenvolvimento` e
  `ado::Desenvolvido`; no reteste, `ado::Em Teste`; corrigida = `ado::Concluído` e fechada; reaberta = reabrir
  a mesma Task e voltar a `ado::Não Iniciado`;
- a cada rodada, um comentario na Task: rodada, `branch @ commit`, resultado (Persiste, Corrigida, Reaberta).
  Esse e o **Acompanhamento** (antes era tabela no arquivo).

Criar e mudar Tasks e gravacao em sistema: mostre o lote ao analista e grave com um OK. Sem acesso ao
GitLab, use o modo antigo e migre depois: um arquivo `INC-<nn>-<Dnn>-<tema-curto>.md` em
`inconformidades/`, no destino que `contexto/TESTES.md` indicar. O texto que vai ao developer tem quatro topicos, nesta ordem e com estes rotulos:

- **\*Inconformidade:\*** o que esta errado — objetivo, sem detalhe desnecessario.
- **\*Comportamento Esperado:\*** o que e preciso para aprovar o criterio de aceite — objetivo; cite a HU e,
  se ajudar, a EF (o registro e interno, vai ao developer; **nunca ao cliente**).
- **\*Passos para reproduzir:\*** perfil do usuario e os passos por menu ate o problema. No teste so de
  codigo, descreva o caminho esperado na tela e marque "a confirmar na operacao".
- **\*Referências:\*** ambiente e login (usuario de teste, **nunca a senha**), branch @ commit e
  `arquivo:linha`, insumos (requerimento/ponto de teste, prints). Json Response e cabecalho do console so
  quando forem relevantes; senao, tire a linha. Sem dados pessoais reais.

Regras:
- Uma inconformidade por problema. O mesmo defeito em dois criterios: um registro, citando os dois.
- No relatorio, a secao "Pendencias para o dev" lista os identificadores com o link de cada Task.
- Mostre o texto ao analista antes de gravar. A Task no GitLab ja e o envio ao developer; avise no canal
  interno que o `TESTES.md` indicar, se houver.

## Relatorio

Use `modelos/relatorio.md` (o analista pode trocar o modelo em `TESTES.md`). Nome:
`AAAA-MM-DD-HHMM-R<nn>-teste-<demandas>.md`, na pasta indicada em `TESTES.md`; e documento interno, vai ao
cliente so se o analista pedir. Ao terminar: atualize o `HISTORICO.md`, mostre a tabela-resumo e a evolucao
desde a rodada anterior, e siga o "Depois" do `TESTES.md` (ficha, portao, pendencias).
