---
description: Cria uma Ordem de Servico (pasta, ficha OS.md, caixa de entrada e linha no Registro)
argument-hint: "[titulo ou numero da OS]"
---

# Nova Ordem de Servico

Argumento opcional: `$ARGUMENTS` (titulo da OS ou um numero, ex.: `T002/2026` ou `087/2026`).

Antes de tudo, leia `Ordens de Serviço/Ordemdeservico.md`: numeracao, estrutura da pasta, modelo da
ficha estao la; o **Registro de OS** fica em `Ordens de Serviço/REGISTRO.md`. Siga-o; este roteiro so ordena os passos.
Linguagem simples, **uma pergunta por vez**.

## 1. Numero

- Pergunte se ja existe o **numero definitivo** da OS (definido pelo cliente no chamado da OS).
  - Sim: use `[numero]/AAAA`. Confira no Registro se ele ja nao existe.
  - Nao: mostre as OS **planejadas** no Registro (status "Planejada") e pergunte se e uma delas.
    Se nao for, use o **proximo numero temporario livre** do Registro. Nunca reaproveite numero.
- Pasta: numero com `/` trocado por `-` (`T003-2026`, `087-2026`). Se a pasta ja existir, pare e avise.

## 2. Apelido

Pergunte sempre o **apelido** da OS: duas ou tres palavras que identificam o assunto, para controle
interno do analista e da equipe. Se o analista nao tiver um, sugira a partir do assunto e confirme.

## 3. Dados minimos

Pergunte (uma de cada vez, aceitando "nao sei" — vira `—` na ficha):
1. Titulo curto da OS.
2. Superintendencia principal (lista em `contexto/SUPERINTENDENCIAS.md`); outras atendidas, se houver.
3. Sistema no OSMIO (lista no modelo da ficha).
4. Tipo: Manutencao Evolutiva ou Sustentacao.
5. Sprint (`SPRINT<n>` = n-esima entrega do modulo).

Superintendencia nova: crie a ficha em `contexto/SUPERINTENDENCIAS.md` pelo modelo e avise.

## 4. Criar

- `Ordens de Serviço/<pasta>/_CAIXA_DE_ENTRADA/.gitkeep`
- `Ordens de Serviço/<pasta>/OS.md` pelo modelo do `Ordemdeservico.md`, com:
  `Apelido` preenchido; Etapa `Planejamento › consolidando demandas`; `Numero anterior` preenchido se veio
  de OS planejada com outro numero; historico `AAAA-MM-DD — OS criada`. Nao crie as outras pastas (so
  no primeiro documento).

## 5. Registro

No `REGISTRO.md`:
- OS nova: acrescente a linha no Registro. OS que estava planejada: atualize a linha existente
  (status, titulo, link da pasta, apelido).
- Se usou o proximo temporario livre, avance o "Proximo numero temporario livre".

## 6. Caixa de entrada

Se a pasta ja tinha documentos (ex.: o analista criou a caixa antes), faca a triagem conforme o
`Ordemdeservico.md`: leia cada um, mostre uma tabela `arquivo | destino | novo nome | motivo` e so
mova depois do OK do analista. Registre no indice "Documentos" e nas "Pendencias" da ficha o que
os documentos revelarem.

## 7. Fechar

- `git add` da pasta da OS, do `REGISTRO.md` (e de `contexto/SUPERINTENDENCIAS.md`, se mudou),
  commit em portugues (`OS <numero>: criada — <titulo>`) e `git push origin main`.
- Resuma ao analista: numero, apelido, pasta, o que ficou como `—` e o proximo passo do fluxo
  (consolidar demandas e enviar o E2 para aprovacao do escopo).
