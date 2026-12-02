---
name: osmio
description: Registra no OSMIO (sistema interno da Tecnomapas, https://osmio.suportetm.com.br) a Solicitacao, a Ordem de Servico e as Demandas de uma OS do cliente, pelo navegador embutido, a partir da ficha OS.md e dos arquivos de 01_Demandas. Use quando o analista pedir para cadastrar, registrar ou copiar solicitacao, OS ou demandas no OSMIO, ou para conferir o que ja esta la.
---

# OSMIO — Solicitacao, OS e Demandas

O OSMIO **nao tem API** (pedido de melhoria em `Ordens de Serviço/Ordemdeservico.md`). Trabalhe pelo
navegador embutido (`mcp__Claude_Browser__*`). O login e do analista: abra a tela e, se cair em
`/auth`, peca para ele entrar. **Nunca digite senha.**

**Antes de cada clique que grava** (Salvar, Criar Demanda, Vincular), mostre o formulario preenchido
(screenshot ou resumo) e espere o OK do analista. Leitura e preenchimento nao precisam de OK.
O app e lento para carregar: apos navegar, espere ~2 s e confira com `get_page_text`.

## Estrutura do OSMIO

```
Solicitacao (/solicitacoes)  ── vincula ──>  Demanda  <── pertence a ──  OS (/ordens-servico)
 item da planilha do setor                    "01 — <assunto>"            "OS<nnn>/<aaaa> - <SIGLA> SPRINT<n> - <tema>"
```

Status da solicitacao: Aberta → Em OS (quando ganha demanda vinculada). Valores em UST/R$ e
**Itens de Servico** das demandas sao do financeiro — **nao preencher**.

## 1. Solicitacao (uma por item da planilha do setor)

Antes, confira na lista (2 paginas, 10 por pagina) se o item ja existe; solicitacoes antigas podem
estar sem o prefixo.
**Item duplicado na planilha** (dois itens com o mesmo numero): avise o analista antes de cadastrar,
para que o cliente atualize a planilha (ex.: o outro item vira `33a`). Nao escolha sozinho.
`Nova Solicitacao` → campos:
- **Titulo:** `<prefixo><numero do item> <texto da coluna "Demanda Geral" da planilha>` (ex.: `F70 Adequacao da template da ASV...`).
  O prefixo diferencia itens de mesmo numero em setores diferentes (`H01`, `F01`). Ele depende do **Sistema**
  da solicitacao e esta em `Prefixo da solicitacao`, na ficha do setor em `contexto/SUPERINTENDENCIAS.md`.
  Sistema sem prefixo na ficha: pergunte ao analista e registre a resposta na ficha.
- **Descricao:** o texto da "Demanda Geral" (e observacoes de negocio relevantes).
- **Tipo:** Melhoria (ou Bug / Mudanca de Layout, conforme o caso).
- **Sistema:** o da superintendencia, nome exato no campo `Sistema no OSMIO` de `contexto/SUPERINTENDENCIAS.md` (ex. do perfil SEMA: `SIGA SUGF`).
- **Solicitante:** `Solicitante <SIGLA>`, ou o responsavel do setor se estiver cadastrado no OSMIO.
- **Responsavel** (obrigatorio): a area de negocios do cliente (perfil SEMA: `Área de negócios SEMA`) quando a solicitacao vem da planilha do setor (padrao).
  As outras opcoes (Desenvolvedor, Analista de Requisitos) so por orientacao do analista.
- **Inicio / Entrega previstos:** em branco, salvo orientacao.
- Anexos: opcional (oficio, ata).

## 2. Ordem de Servico

`Nova OS` (`/ordens-servico/nova`) → campos:
- **Numero da OS:** `OS<nnn>/<aaaa> - <SIGLA> SPRINT<n> - <tema>` (sem numero definitivo: `OS###/<aaaa> ...`;
  OS so com Redmine, sem numero do contrato: `<redmine>/<aaaa> - <SIGLA> SPRINT<n> - <tema>`, ex.: `12345/2026 - <SIGLA> SPRINT1 - <tema>`).
- **Renomear/editar a OS:** na OS → **Acoes** → **Editar** → campo `numero_os` (React: setar o valor com o
  setter nativo de `HTMLInputElement` e disparar `input`/`change`) → **Salvar**; conferir apos recarregar.
- **Tipo:** Manutencao Evolutiva | Sustentacao (| Governanca).
- **Sistema:** o da superintendencia.
- **Data de Inicio:** **obrigatoria** — use a data de criacao, salvo orientacao. **Data de Fim:** em branco ate haver previsao.
- **Status:** Orcando.

Confira antes na lista (filtro de status Orcando) se a OS ja existe.

## 3. Demandas (dentro da OS → `Nova Demanda`)

Uma por arquivo `01_Demandas/AAAA-MM-DD-D<n>-*.md`:
- **Titulo:** `<nn> — <Assunto>` (ex.: `01 — Configuracao da validacao...`).
- **Tipo de Demanda:** a categoria com maior esforco da demanda:
  `1.1 - C#JAVA`, `1.2 - MIDDLE`, `1.3 - DEVOPS`, `1.4 - ORACLE`, `1.5 - GEO`, `2.1 - QUALIDADE`
  (existem tambem 2.2 DADOS, 2.3 GOVERNANCA, 2.4 IA, 2.5 LGPD).
- **Complexidade:** a da demanda (Baixa | Media | Alta).
- **Solicitante:** o mesmo da solicitacao.
- **ID Controle:** `D<nn>` (ex.: `D01`).
- **Valor Fixo:** em branco.
- **Descricao** (editor rico): a Descricao, depois os subtitulos **Criterio de aceitacao**,
  **Memoria de Calculo** e **Frentes de Esforco** com o texto do arquivo. Use os botoes do editor
  (Subtitulo, Lista com marcadores) ou cole HTML equivalente; confira o resultado na tela.
- Botao **Criar Demanda e Continuar** para a proxima; **Criar Demanda** na ultima. Ao criar, o OSMIO
  sugere sozinho os itens de servico (UST) por IA — deixe como esta, o financeiro revisa.

### Dicas de automacao (comprovadas)
- Os combobox do dialogo sao, na ordem: Tipo, Complexidade, Solicitante. Clique no combobox e
  escolha a opcao por JS (`[role=option]` com texto exato) — clique por coordenada erra a opcao.
- Descricao: o editor e TipTap/ProseMirror. Converta o `.md` da demanda em HTML
  (`<p>`, `<h3>`, `<ul><li><p>`, `<strong>`) e cole com um `ClipboardEvent('paste')` cujo
  `DataTransfer` tem `text/html`. Confira depois: 3 `h3` e as listas.
- Titulo e ID Controle: clicar no campo e digitar (`computer type`), ou setar com o setter nativo de
  `HTMLInputElement` + eventos `input`/`change` (funciona em `titulo`, `id_controle`, `numero_os`, `data_inicio`).
- Combobox por JS: `pointerdown` + `mousedown` + `click` no `[role=combobox]`, esperar ~600 ms e clicar
  na opcao (`[role=option]` ou `[cmdk-item]`) com o texto exato. No dialogo de Solicitacao isso nao abre:
  clique por coordenada e escolha a opcao `[cmdk-item]` por JS.
- **Nao use Escape** dentro de um dialogo: fecha o formulario inteiro e perde o preenchido.
- Status da solicitacao: o primeiro botao **Editar** depois de **Comentar** e o do STATUS.

## 3b. Editar uma demanda ja cadastrada

Na pagina da demanda (`/demandas/<uuid>`, abre pelo titulo na OS) → botao **Editar demanda** → o editor
fica editavel → **Salvar**. Para trocar um trecho sem perder a formatacao: selecione o texto exato com
`Range` no no de texto do ProseMirror e `document.execCommand('insertText', false, novo)`. Confira
depois de recarregar a pagina. Mantenha o `.md` de `01_Demandas/` igual ao OSMIO.

## 4. Vincular demandas a solicitacao

Na solicitacao → **Vincular demanda** → escolher cada demanda da OS (use `find` pelo titulo e clique
pela ref). O status da solicitacao **nao muda sozinho**: passar de Aberta para "Em OS" e manual
(Editar no campo STATUS da barra lateral → escolher a opcao por JS). Opcoes: Aberta, Em triagem, Aprovada,
Em OS, Entregue, Fechada, Recusada, Duplicada.

## 5. Registrar na ficha

Na `OS.md`: campo `OSMIO` com o link da OS (`/ordens-servico/<uuid>`), link da solicitacao, e
historico. Commit e push conforme as regras do repositorio.
