---
name: emails-protocolares
description: Gera rascunhos dos e-mails protocolares de uma Ordem de Servico (OS) do SIGA para a SEMA — E1 (formalizar inclusao em solicitacao), E2 (aprovacao de escopo), E5 (entrega para homologacao) — a partir dos modelos e da ficha da OS. Use quando o analista pedir para escrever, preparar ou enviar um desses e-mails, ou quando o fluxo da OS chegar a um portao que exige e-mail.
---

> **Perfil SEMA.** Esta skill segue os padroes da SEMA-MT (`perfis/sema/PERFIL.md`). Para outro
> cliente, confira o perfil em `contexto/ANALISTA.md` e use os modelos de `perfis/<perfil>/`.

# E-mails protocolares da OS

Os e-mails sao a **evidencia formal** dos portoes da OS (ver `Ordens de Serviço/Ordemdeservico.md`,
secao "E-mails protocolares"). O Claude **so gera rascunhos**; quem revisa e envia e o analista.
Nunca enviar e-mail.

## Modelos

| Codigo | Modelo | Quando |
|---|---|---|
| E1 | **sem modelo fixo**: formalizacao livre (ver abaixo) | Inclusao/alteracao em solicitacao |
| E2 | [`perfis/sema/modelos/emails/E2-aprovacao-escopo.md`](../../../perfis/sema/modelos/emails/E2-aprovacao-escopo.md) | Demandas consolidadas; pedir aprovacao do escopo |
| R3 | — (RESPOSTA do setor ao E2; so arquivar) | Aprovacao do escopo |
| R4 | — (RESPOSTA do fiscal; so arquivar) | Aprovacao do orcamento |
| E5 | [`perfis/sema/modelos/emails/E5-entrega-homologacao.md`](../../../perfis/sema/modelos/emails/E5-entrega-homologacao.md) | Versao instalada e conferida em homologacao; artefatos entregues no SVN |
| R6 | — (RESPOSTA do cliente; so arquivar; opcional se tudo estiver "Homologado" ou "Homologado com Ressalvas" no Redmine) | Aprovacao da homologacao |

E = ENVIAR (o analista envia); R = RESPOSTA (chega do cliente; a skill `triagem` monitora). Numeracao unica, na ordem do fluxo.

Siga o modelo **literalmente**: mesma estrutura, frases fixas e ordem. So substitua os campos `[...]`.

**E5 (entrega para homologacao):** insumo e o **numero do Redmine oficial** da OS; o nome vem do chamado.
Para: responsavel da area da OS. Cc: a lista "Copia padrao do E5" de `contexto/SUPERINTENDENCIAS.md`.
A versao e citada pelo **modulo e nome** (sem numero: ele so e gerado para a producao). O corpo traz
o **changelog** da versao, o mesmo texto do script de versionamento (skill `script-versionamento`): um
item por demanda (ou por funcionalidade), `[#<tarefa de homologacao no Redmine>] <o que mudou>`, curto. Pre-requisitos
(portao da Execucao): artefatos entregues no SVN, operacionais de homologacao atendidas e instalacao
conferida; se faltar algum, avise antes de gerar o rascunho.

**E1 (formalizacao livre):** texto curto e cordial, sem estrutura fixa. Obrigatorio: citar a OS em
planejamento (numero e nome), dizer o que foi incluido ou alterado e em qual solicitacao, e enviar ao
**responsavel da area da OS** (`contexto/SUPERINTENDENCIAS.md`).

## Passos

1. Identifique a OS e leia a `OS.md` (nome oficial, Redmine, superintendencia, demandas e as
   solicitacoes que cada uma atende) e as demandas em `01_Demandas/`.
2. Destinatario: **responsavel** da superintendencia em `contexto/SUPERINTENDENCIAS.md`. Copia (Cc):
   a lista padrao do e-mail nessa mesma ficha (secao "Copias padrao dos e-mails"); sem lista, pergunte. Se o responsavel estiver "a definir", pergunte.
3. Preencha o modelo. Campo faltando ou incerto (ex.: numero da solicitacao na planilha): use o que
   houver na ficha, marque `[CONFIRMAR: ...]` no rascunho e avise.
4. Grave o rascunho em `_Comunicacao/AAAA-MM-DD-E<n>-rascunho-<tema>.md` com cabecalho
   `Para / Cc / Assunto` e o corpo pronto para colar. Texto com acentuacao correta.
5. Com o conector do Gmail ativo (conta de trabalho do analista, em `contexto/ANALISTA.md`), crie tambem o
   **rascunho** no Gmail (`create_draft`, com `htmlBody` e `includeSignature`). **Nunca** use `send_message`.
   Para arquivar respostas (ex.: aprovacao do escopo), busque com `search_threads`.
6. Atualize a ficha: pendencia "Enviar o E<n>" com o caminho do rascunho; historico.
7. Commit e push conforme as regras do repositorio.

Depois do envio pelo analista: salvar o e-mail enviado (PDF) em `_Comunicacao/`, marcar a pendencia
e, quando chegar a resposta (ex.: aprovacao do escopo), arquiva-la e avancar o marco da OS.
