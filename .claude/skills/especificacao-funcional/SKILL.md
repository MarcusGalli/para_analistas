---
name: especificacao-funcional
description: Gera ou atualiza a Especificacao Funcional (EF) das demandas de uma Ordem de Servico (OS) do cliente — uma EF por demanda (EFnn-Dn), documento interno que explica ao desenvolvedor O QUE queremos (historia, atores, AS-IS/TO-BE, regras RN##-D#, criterios CA##-D#, cenarios, dados para teste, em aberto, telas), sem caminho tecnico. Use quando o analista pedir "EF", "Especificacao Funcional", "Documento Dev" (nome antigo), especificacao para o desenvolvedor ou handoff ao dev.
---

# EF — Especificacao Funcional (uma por demanda)

Documento **interno** (nao vai ao cliente nem ao SVN; o cliente recebe HU e OSMIO) que entrega ao
desenvolvedor **o que queremos** de uma demanda da OS. O **como** fica com o dev: ele pensa, analisa,
divide em tarefas e decide o caminho. Antigo "Documento Dev".

**Quando:** na **Preparacao Tecnica** (escopo aprovado) e refinada na Execucao. O dev so comeca a demanda
com a EF pronta. EF criada **sem o R3 (aprovacao do escopo)** e risco: registre no campo `Riscos assumidos` da ficha
(a decisao de seguir e do analista).

**Uma EF por demanda**, sem documento unico: `EFnn-Dn`, onde `nn` e o numero sequencial da EF na OS e
`Dn` a demanda (ex.: `EF01-D1`, `EF02-D2`). Revisao da mesma EF mantem o nome.

## Entradas

Leia a `OS.md`, as demandas em `01_Demandas/` (Descricao e Criterio de aceitacao = texto do OSMIO), as HUs
da OS (historia, cenarios, regras) e as telas em `01_Demandas/anexos-solicitacoes/`. O codigo e o banco
servem para entender o AS-IS, mas **nao aparecem** no documento.

## Regras

- **Nada tecnico:** sem projeto, classe, codigo, tabela, servico, componente, branch, MR, script, commit
  ou "o que fazer". Se um caminho for realmente obrigatorio, ele entra como regra de negocio com o
  **porque** e o **risco** de uma alternativa indesejada.
- **Reaproveitar textos:** criterios = OSMIO, sem mudar uma palavra; historia, regras, cenarios e em
  aberto = HU. Nao reescrever.
- **Nada generico ou subjetivo** ("tempo aceitavel", "bonita", "sempre deve", "atender todos", "nunca",
  "facil"): numero e condicao, lista fechada ou comportamento observavel.
- **Escopo sem coringa:** decisoes fechadas e orcaveis; nada de "se o setor decidir, ajusta na homologacao".
  Duvida do setor vai para "Em aberto" com a **regra v1** fechada.
- **Sinceridade util:** pode dizer que algo ja existe sem OS, nunca foi homologado etc.
- Cenarios que dependem de planilha do cliente ganham **um exemplo pequeno com numeros**.
- Sem "Notas do dev" e sem instrucoes sobre o que o dev ja sabe fazer (conferir codigo, reproduzir antes...).
- Nao dividir a demanda em tarefas: isso e do dev.

## Estrutura (copie `modelo.html` desta pasta, com uma demanda so)

Cabecalho: `EFnn-Dn — <titulo da demanda>`, OS, data e versao; Como ler (curto); Pronto quando.

Corpo, nesta ordem:
1. Ficha: solicitacao, complexidade do OSMIO (Baixa/Media/Alta), HU, dependencia de outras EF/demandas.
2. Historia (Como / quero / para).
3. Objetivo e resultado esperado: resumo humano e direto da Descricao do OSMIO.
4. Atores.
5. Como o sistema esta hoje (AS-IS) × Como deve ficar (TO-BE), lado a lado.
6. Regras de negocio: um paragrafo por regra, `RN01-D6: texto` (dois digitos).
7. Criterios de aceitacao: um paragrafo por criterio, `CA01-D6: texto`, iguais ao OSMIO.
8. Cenarios (Dado / Quando / Entao).
9. Dados para teste.
10. Atencao (se houver) e Em aberto (pergunta + *v1*).
11. Telas, marcadas `Hoje` ou `Protótipo`. O prototipo para o dev (situacao A) nasce aqui, antes do
    desenvolvimento, em `02_Documentacao/prototipos/`, e depois vai para a HU e o SVN. Tela nova ou
    alterada sem imagem: ofereca gera-la com a skill `mockup-telas` (secao "Prototipo de uma OS").

## Gravar e publicar no GitLab

A EF **e a descricao do PBI da demanda** no GitLab da empresa. Projeto, acesso, nomes de milestone,
labels, pastas e o de-para com o SVN estao em `contexto/GITLAB.md`. Na duvida sobre o padrao, faca como o
projeto de referencia citado la.

1. **Rascunho local:** escreva em `03_Desenvolvimento/EFnn-Dn-<tema-curto>.html` (modelo desta pasta), com as
   imagens por caminho relativo. E a fonte que se edita.
2. **Converter:** `python -I -X utf8 ferramentas/ef_para_gitlab.py <ef.html> <saida.md> <base_url_imagens>`
   (cenarios viram blocos `gherkin`, Atencao e Em aberto viram alertas, "Pronto quando" vira checklist).
3. **Imagens:** suba as telas como uploads do projeto (`POST /projects/:id/uploads`) e use a URL
   `/uploads/<hash>/<nome>` como base. Funciona mesmo com o `main` protegido.
4. **Itens no GitLab** (uma gravacao por lote, com o OK do analista):
   - **Milestone** da OS (cria se nao existir);
   - **Feature** da solicitacao (`type::Feature`, sem milestone), se ainda nao existir;
   - **PBI** da demanda (`type::PBI` + `ado::Analisado`, na milestone), descricao = uma linha com o link da
     pasta de documentos da OS e da Feature, seguida da EF convertida; ligado a Feature por `relates_to`;
   - cada item de **Em aberto** vira uma **Task** ligada ao PBI (`type::Task` + `ado::Em Analise`, na
     milestone, titulo `ABERTO-nn-Dn - <pergunta curta>`): descricao com a pergunta, a regra v1, a fonte e a
     quem foi perguntado. Na EF, o quadro "Em aberto" cita o numero de cada Task.
5. **Documentos da OS** (HU, prototipos, telas de hoje, referencias) vao para `docs/OS-NNN-AAAA/` no
   repositorio por branch `docs/OS-NNN-AAAA` + MR (`type::Docs`, na milestone), nas pastas de `contexto/GITLAB.md`.
6. **Resposta do setor a um Em aberto:** comentario na Task com a decisao, a data e a fonte (e-mail, ata);
   feche a Task (`ado::Concluído`), atualize a regra na EF do PBI (nova versao no cabecalho) e o rascunho local.
7. **Revisao da EF:** edite o rascunho, converta de novo e substitua a descricao do PBI; a versao do
   cabecalho muda. O historico do PBI guarda as anteriores.

- Envio por arquivo (quando o analista pedir): `uv run ferramentas/embutir_imagens.py <fonte.html>` gera
  `<fonte>-envio.html` com as imagens embutidas, fora do git.
- As inconformidades dos testes (skill `teste-demandas`) viram Tasks ligadas ao mesmo PBI.
- Confira: uma EF por demanda, RN/CA numerados com o `-Dn` certo, telas carregando no PBI e nenhum termo tecnico.
- Na `OS.md`: coluna **EF** da rastreabilidade (`EFnn` + link do PBI), historico e indice de documentos.
  Commit e push conforme as regras do repositorio.
