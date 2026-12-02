# Changelog

## 0.1 — 2026-12


### Ponto de partida (v0.0, tag `v0.0`)

O seed `MarcusGalli/para_analistas` era um **ambiente tecnico** para o analista trabalhar com o Claude:

| Item | O que fazia |
|---|---|
| `/iniciar` | Cria o repositorio do projeto a partir do seed (etapa 0), verifica projetos, SVN, bancos e skills |
| `ferramentas/db.py` | Consulta somente leitura aos bancos (SELECT/WITH, transacao READ ONLY) |
| `ferramentas/mockup.py` + skill `mockup-telas` | Mockup fiel as telas do sistema, PNG por estado, pacote autocontido (entrou depois de 10/2026) |
| `contexto/` | Fichas de PROJETOS, SVN, BANCOS e SKILLS mantidas pelo Claude |
| `CLAUDE.md` | Regras de segredos, banco, codigo-fonte e SVN |

Nao havia **fluxo de Ordem de Servico**: nada de orcamento, demandas, OSMIO, Redmine, e-mails,
especificacao, teste, homologacao ou garantia.

### O que a v0.1 traz (281 commits, 23/10 a 01/12/2026, usados em ~15 OS reais)

### 1. Fluxo de OS de ponta a ponta
- **Regras gerais** (`Ordens de Serviço/Ordemdeservico.md`): papeis, entidades, numeracao, ciclo de
  vida com **portoes** (R1–R6), impedimento, estrutura da pasta da OS e modelo da ficha `OS.md`.
- **Registro de OS** separado das regras (cada analista tem o seu).
- **Regras consolidadas na pratica:** demandas congeladas apos o orcamento; develop nao e entrega
  (entrega formal na release); R4 = parecer do fiscal; "Homologado com Ressalvas" cumpre o portao;
  ciclo do PBI so avanca (Em Teste pelo dev, Concluido pelo analista).

### 2. Comandos e skills
| Etapa | Comando / skill |
|---|---|
| Abrir OS | `/nova-os` |
| Chegou algo (pasta de entrada, Gmail) | `triagem` |
| Onde esta a OS | `situacao-os` (+ painel) |
| Escopo e orcamento | `consolidar-demandas` (Memoria de calculo, frentes de esforco) |
| Registro interno | `osmio` (Solicitacao, OS, Demandas pelo navegador) |
| Comunicacao formal | `emails-protocolares` (E1, E2, R3, R4, E5, R6 — numeracao unica) |
| Especificar | `especificacao-funcional` (EF por demanda, interna; envio com imagens; PBI no GitLab) |
| Documentar para o cliente | `hu` (.docx), `mockup-telas` (prototipo na pasta da OS), `modelo-dados` |
| Testar | `teste-demandas` (por codigo e por operacao; rodadas; inconformidades INC-nn-Dnn) |
| Homologar / implantar | `redmine` (tarefas de homologacao, Deploy), `script-versionamento` |
| Pos-entrega | `garantia` (garantia x sustentacao) |

### 3. Integracoes
- **OSMIO** (Tecnomapas) e **Redmine** do cliente — sem API, pelo navegador embutido.
- **Gmail** da conta de trabalho — leitura para a triagem, rascunhos dos e-mails protocolares.
- **GitLab** da empresa — padrao milestone = OS, Feature, PBI com a EF, Tasks de Em aberto e INC
  (`ferramentas/ef_para_gitlab.py`).
- **SVN** do cliente — so entregaveis, na pasta da OS.

### 4. Painel das OS
Plugin `painel-os` (`plugins/` + `.claude-plugin/marketplace.json`): le o Registro e as fichas,
mostra fase e pendencias, botoes por fase acionam as skills.

### 5. Perfil de cliente
O que e da SEMA (Redmine, SVN, modelos .docx/e-mails, superintendencias, versionamento do SIGA)
sai das skills e vai para `perfis/sema/`. Outro cliente = outro perfil, mesmas skills.

### Nao foi para o seed (fica no repositorio do analista)
Pastas e Registro de OS, fichas preenchidas (`ANALISTA`, `SUPERINTENDENCIAS`, `TESTES`, `AMBIENTES`,
`GITLAB`), memoria do Claude, skill `integracao-titulos-simlam` (tarefa de um setor).
