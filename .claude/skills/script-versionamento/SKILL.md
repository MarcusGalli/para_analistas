---
name: script-versionamento
description: Gera o script de versionamento (INSERT em SIGA2_PORTAL.VERSAO_SISTEMA) de uma versao do SIGA — para HOMOLOGACAO (sem numero de versao, identificada por modulo e nome) e para PRODUCAO (com o numero x.y.z) — com o changelog das demandas referenciando o numero da tarefa de homologacao no Redmine. Use quando o analista pedir script de versionamento, script de versao, changelog da versao, registrar versao, ou quando a OS chegar ao fim da Execucao (entrega para homologacao) ou a Conclusao (producao).
---

> **Perfil SEMA.** Esta skill segue os padroes da SEMA-MT (`perfis/sema/PERFIL.md`). Para outro
> cliente, confira o perfil em `contexto/ANALISTA.md` e use os modelos de `perfis/<perfil>/`.

# Script de versionamento

Toda versao leva script: o de versionamento e o **caso minimo** de qualquer entrega. Registra a versao em
`SIGA2_PORTAL.VERSAO_SISTEMA`. A garantia (skill `garantia`) usa o mesmo modelo.

| Ambiente | Quando | Versao | Arquivo (em `03-BancoDados/02 - ScriptSQL`) |
|---|---|---|---|
| Homologacao | fim da Execucao, junto com a entrega no SVN e o E5 | **sem numero**: modulo e nome da versao (ex.: `SUGF Sprint2 Manejo Florestal`) | `01-VERSAO-HOMOLOGACAO-OS<nnn>.sql` |
| Producao | Conclusao, depois de tudo homologado | numero `x.y.z`, gerado so para a producao (a SEMA controla a numeracao) | `01-VERSAO-<x-y-z>-OS<nnn>.sql` |

## Changelog (campo DESCRICAO)

Curto e objetivo, **sem abertura e sem titulo da tarefa**. So itens, separados por uma linha em branco:

```
[#12340] Agora é possível editar informações de títulos emitidos, informar justificativa para a alteração e gerar uma nova versão do documento, mantendo o histórico das versões anteriores.

[#12341] A prorrogação de títulos agora considera impedimentos definidos pelo servidor responsável. Quando houver bloqueio registrado, o sistema impedirá automaticamente a solicitação de prorrogação pelo usuário.
```

- Cada item comeca pelo(s) **numero(s) da tarefa de homologacao no Redmine** (subtarefa da OS, coluna
  "Redmine homologacao" da ficha), nao o numero da OS, para a SEMA rastrear de onde veio cada mudanca.
- Depois, uma ou duas frases sobre o que mudou para o usuario, em linguagem de negocio, numa linha so.
- **Muitas demandas:** una numa so entrada as demandas da mesma funcionalidade, com todos os numeros:
  `[#12341] [#1234] [#12345] Ajuste nas templates de LP, LO, LOP e LI para exibição automática do número do
  processo ANM associado, garantindo padronização documental e conformidade com exigências do setor mineral.`
- Toda tarefa entregue na versao aparece em alguma entrada.
- Objetivo e nao exaustivo. E o **mesmo texto** do changelog do E5 e da Tarefa de Versionamento.
- Nunca citar a EF: ela e interna.

## Modelo

```sql
-- Script de versionamento — OS <nnn>/<aaaa> — <HOMOLOGACAO | PRODUCAO>
-- Registra a versao em SIGA2_PORTAL.VERSAO_SISTEMA. Schema proprietario explicito.

-- Conferencia ANTES (nao deve haver linha):
SELECT ID, VERSAO, DATA_INSTALACAO FROM SIGA2_PORTAL.VERSAO_SISTEMA
 WHERE VERSAO = '<VERSAO>';

INSERT INTO SIGA2_PORTAL.VERSAO_SISTEMA (
  ID, VERSAO, DATA_INSTALACAO, DESCRICAO, PROJETOS, OBSERVACAO
) VALUES (
  SIGA2_PORTAL.SEQVERSAOSISTEMA.NEXTVAL,
  '<VERSAO>',
  SYSDATE,
  TO_CLOB(q'[[#<tarefa>] <o que mudou para o usuario>

[#<tarefa>] [#<tarefa>] <o que mudou, unindo demandas da mesma funcionalidade>]'),
  TO_CLOB(q'[[
  { "projeto" : "<projeto>", "versao": "<versao do projeto>" }
  ]]'),
  NULL
);

-- Conferencia DEPOIS (uma linha):
SELECT ID, VERSAO, DATA_INSTALACAO FROM SIGA2_PORTAL.VERSAO_SISTEMA
 WHERE VERSAO = '<VERSAO>';

-- Rollback:
-- DELETE FROM SIGA2_PORTAL.VERSAO_SISTEMA WHERE VERSAO = '<VERSAO>';
```

### Campo VERSAO (padrao obrigatorio: e o que aparece no login e no "Sobre")

- O portal (`portal-web`) mostra no **login** so o texto **antes do primeiro `" - "`**, e no "Sobre" mostra
  `Versão <VERSAO>`. A "ultima versao" e a de `DATA_INSTALACAO` mais recente (depois o ID).
- Padrao: **`SIGA Versão <identificador> - Módulo <Módulo> - <SIGLA>`**, com o identificador colado em
  "SIGA Versão" e **nenhum `" - "` antes dele**.
  - Producao: `SIGA Versão 2.63.0 - Módulo Licenciamento - SUIMIS` → login "SIGA Versão 2.63.0".
  - Homologacao: `SIGA Versão <nome da versão> - Módulo <Módulo> - <SIGLA>` → login "SIGA Versão <nome>".
- Erros ja vistos no SVN: `SIGA Versão - 2.39.0 - ...` e `Versão SIGA Versão - 2.25.0 - ...` mostram so
  "SIGA Versão" / "Versão SIGA Versão" no login, sem o numero.
- Use `SYSDATE` em `DATA_INSTALACAO` e `TO_CLOB(q'[...]')` nos textos (aceita aspas e acentos).

### Campo PROJETOS (informado pelo dev)

- Quem informa e o **dev**, ao criar os MRs e versionar os projetos da versao. O analista so confere e copia;
  nunca invente nem deduza versoes.
- Formato obrigatorio: **array JSON de objetos `{ "projeto": "<nome>", "versao": "<x.y.z>" }`**, um por
  projeto. Outro formato (ex.: `{"arrecadacao-server": "1.14.17"}`, ja visto no banco) faz o "Sobre" nao
  listar os projetos.

## Passos

1. Leia a ficha da OS: demandas, coluna "Redmine homologacao" (numero de cada tarefa), superintendencia,
   modulo e nome da versao (o mesmo do E5).
2. Escreva o changelog (uma entrada por demanda entregue nesta versao) e confirme com o analista.
3. Projetos e versoes: **peca ao dev** (ele versiona os projetos ao criar os MRs) e confira o formato.
4. Grave em `<OS>/03_Desenvolvimento/` com o nome da tabela acima. Na producao, o numero vem da Tarefa de
   Versionamento (projeto Controle de Versoes; ver skill `garantia`, passo 6).
5. Vai ao SVN na entrega (homologacao) e anexo a tarefa operacional de scripts (homologacao: Scripts;
   producao: Implantar Script de Banco). **Quem executa e a SEMA/analista**, nunca o Claude.
6. Ficha: portao "script de versionamento" e historico.
