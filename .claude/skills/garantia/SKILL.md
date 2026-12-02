---
name: garantia
description: Conduz a correcao de uma inconformidade (bug) do SIGA que chegou pela aba Sustentacao da planilha de solicitacoes — decide se e garantia ou sustentacao, e, sendo garantia, prepara a versao de correcao (FIX) no Redmine: Tarefa de Versionamento com numero de versao e changelog, Implantar Script de Banco com o script de versionamento, e Tarefa operacional de promocao para producao com os MRs. Use quando o analista falar em garantia, hotfix, FIX, inconformidade, item da aba Sustentacao, ou pedir para reservar versao / abrir as tarefas de uma correcao.
---

> **Perfil SEMA.** Esta skill segue os padroes da SEMA-MT (`perfis/sema/PERFIL.md`). Para outro
> cliente, confira o perfil em `contexto/ANALISTA.md` e use os modelos de `perfis/<perfil>/`.

# Correcao de inconformidade em garantia

Regras do Redmine (navegador, sem API, um OK por lote para gravar): skill `redmine`. Login e do
analista; nunca digite senha.

## 1. Entrada

- A solicitacao chega pela **planilha de solicitacoes, aba Sustentacao** (item com codigo do setor,
  ex. `H18` no hidrico). Se vier com sufixo (`21P1`), `P1` e a prioridade e o item e `21`.
- A analise acontece por e-mail, mensagem ou ata de reuniao. Localize a conversa no Gmail (assunto
  costuma descrever o problema, nao o item) e guarde-a como evidencia.

## 2. Garantia ou sustentacao?

Analise a causa (codigo, `git log`/`git blame` nos projetos de `.projetos/`, historico do Redmine):

| Causa | Atendimento |
|---|---|
| Origem **anterior a dezembro de 2024** | OS de **sustentacao** (cobrada) |
| Causada por **intervencao de outra fabrica** | OS de **sustentacao** (cobrada) |
| Causada pela propria fabrica a partir de dez/2024 | **Garantia** (sem OS nova, sem UST) |

Mostre ao analista a evidencia (commit, autor, data, OS de origem) e a conclusao. A decisao final e dele.
Em sustentacao, o caminho e o fluxo normal de OS (`Ordens de Serviço/Ordemdeservico.md`); esta skill
segue so para garantia.

## 3. Correcao (FIX)

Geralmente urgente. Os desenvolvedores corrigem em branch `hotfix/`/`bugfix/` e abrem o **MR** no GitLab.
Peca ao analista os links dos MRs e a versao de cada projeto (`<projeto> x.y.z`, normalmente patch +1
sobre a versao em producao — confira no `README.md` do projeto, que serve de changelog).

## 4. Onde vincular as tarefas operacionais

- Versao vinculada a uma OS → tarefas relacionadas ao chamado da OS.
- Sem OS (caso da garantia) → relacionadas a **Tarefa de Homologacao** em que a inconformidade esta sendo
  ajustada (ou, de forma geral, a tarefa da OS original que esta sendo corrigida).

## 5. Numero da versao do SIGA

No projeto Redmine **"CONTROLE DE VERSÕES DO SIGA EM PRODUÇÃO"** (`/projects/controle-de-versoes-do-siga/issues`),
ordene por data e numero da versao:
- **major.minor** seguem a sequencia geral do SIGA, independente do modulo;
- **patch**: parta da **ultima versao do proprio modulo/setor** e some 1 — mesmo que esse major.minor
  ja tenha ficado para tras. Isso deixa claro qual modulo foi corrigido e evita interferir no trabalho de
  outra fabrica.

Ex.: ultima do Licenciamento SURH = `2.70.0` → correcao = `2.70.1`, ainda que o SIGA ja esteja em 2.72.

## 6. Tarefas no Redmine (um lote, um OK)

**a) Tarefa de Versionamento** — projeto Controle de Versoes.
- Assunto: `SIGA Versão - <major.minor.patch> - Módulo <Módulo> - <SIGLA do setor>`
- Descricao: **changelog** curto, `[#<redmine>] <o que mudou>`, um item por demanda (skill `script-versionamento`).

Antes de criar, procure as tres no Redmine: o analista ou os desenvolvedores costumam abrir parte delas.
Complete apenas o que faltar (campos, relacoes).

**b) Implantar Script de Banco** — no projeto do setor:
`[Homologação] [Produção] - Registrar a versão <x.y.z> <resumo da correção>` (roda nos dois ambientes).
Toda entrega tem no minimo o script de versionamento (anexo `.sql`, schema explicito; modelo completo, com
conferencia e rollback, na skill `script-versionamento`):

```sql
INSERT INTO SIGA2_PORTAL.VERSAO_SISTEMA (
  ID, VERSAO, DATA_INSTALACAO, DESCRICAO, PROJETOS, OBSERVACAO
) VALUES (
  SIGA2_PORTAL.SEQVERSAOSISTEMA.NEXTVAL,
  'SIGA Versão <x.y.z> - Módulo <Módulo> - <SIGLA>',
  SYSDATE,
  TO_CLOB(q'[[#<redmine>] <o que mudou para o usuario, em linguagem de negocio>]'),
  TO_CLOB(q'[[
  { "projeto" : "<projeto>", "versao": "<versao do projeto>" }
  ]]'),
  NULL
);
```
`DESCRICAO` = o mesmo changelog da Tarefa de Versionamento. `PROJETOS` = um objeto por projeto da versao.

**c) Tarefa operacional** — no projeto do setor:
`Promoção da versão para PRODUÇÃO – SIGA Versão <x.y.z> - Módulo <Módulo> - <SIGLA>`.
Descricao: links dos MRs (URL pura, sem `[[ ]]`, que no Redmine vira link de wiki); uma linha
`<projeto> <versao>` por projeto; a dependencia da tarefa de banco (o script de versionamento costuma ser
**pos-requisito**, executado depois da publicacao).

(b) e (c) ficam **relacionadas** a tarefa do passo 4 e entre si; (a) e citada nelas. Atribuido para o
analista. Registre os numeros na ficha (OS original ou registro de garantias) e responda a conversa de
origem com o numero da versao, se o analista pedir.

## Antes de gravar, confirme com o analista

- conclusao garantia x sustentacao; versao calculada; texto do changelog; MRs e versoes dos projetos;
  tarefa a que as operacionais serao relacionadas.
