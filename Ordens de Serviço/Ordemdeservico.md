# Ordem de Servico (OS) — regras gerais

A OS centraliza a entrega de uma ou mais demandas enviadas pelo cliente. Tudo o que for produzido
para uma demanda (solicitacoes, estimativas, documentacao, comunicacao, entregaveis) fica na pasta da
OS, e a OS e a referencia do processo do inicio ate a producao.

## Quem e quem

| Termo | Significado |
|---|---|
| Cliente | Orgao contratante e contrato: ver `perfis/<perfil>/PERFIL.md` (perfil em `contexto/ANALISTA.md`) |
| Setor / superintendencia | Superintendencia ou area finalistica do cliente dona das solicitacoes (Florestal, Hidrico, Licenciamento...). Prioriza, aprova escopo e homologa; o **responsavel do setor** recebe os entregaveis. Cadastro em [`../contexto/SUPERINTENDENCIAS.md`](../contexto/SUPERINTENDENCIAS.md) |
| TI do cliente (ex.: CTI/SEMA) | TI do cliente: atende os Redmines operacionais (configmap/secret, scripts, merge na master), **fiscaliza** as demandas da area finalistica, participa das reunioes e acompanha a qualidade da entrega do ponto de vista de TI |
| Tecnomapas | Empresa contratada; dona do OSMIO. O **financeiro** orca as demandas (UST) e envia o orcamento o cliente — fora do controle do analista |
| Analista | Conduz a OS de ponta a ponta: solicitacoes, demandas, escopo, Redmine, documentacao, homologacao e producao |
| Equipe de desenvolvimento | Recebe a descricao das demandas, prototipa, desenvolve e corrige ate a homologacao |

Nao ha aprovador interno no fluxo; conferencias internas sao cuidado pessoal do analista.

## Entidades

```
Planilha do setor (Google Sheets, uma por superintendencia)
  └─ Solicitacao (item de backlog; quem alimenta e prioriza e o cliente)
        N ── N  Demanda (criada pelo analista no OSMIO: titulo, descricao, criterio de aceite, esforco, memoria de calculo)
                  N ── 1  OS
```

- Uma solicitacao pode gerar uma ou mais demandas; uma demanda pode atender **varias solicitacoes**,
  inclusive de superintendencias diferentes (problemas parecidos, uma solucao).
- Uma demanda e atendida em **uma** OS.
- A OS tem uma superintendencia principal; se atender solicitacoes de outras, registrar na ficha.
- **Cada OS e uma Sprint** (uma entrega). A numeracao e por modulo: "SPRINT3" do Modulo Gestao Florestal
  e a 3a entrega desse modulo; uma superintendencia com varios modulos tem uma sequencia para cada um.
- Inclusao feita pelo analista numa solicitacao (com a concordancia do cliente) **sempre** e
  formalizada por e-mail (E1).
- **Estimativa de esforco** (opcional): relatorio da equipe de desenvolvimento (complexidade, horas,
  regras, premissas) usado como **insumo** para decidir e descrever as demandas da OS. **Nao e o
  orcamento**; fica em `01_Demandas/`.

## Numeracao

- Numero definitivo: `[numero]/AAAA`, **definido pelo cliente** ao cadastrar a OS no Redmine dela
  (em geral depois da aprovacao do escopo, mas **pode chegar antes**: o numero nao significa escopo aprovado).
- Ate la, numero temporario `T[sequencial]/AAAA`. Ao criar uma OS, o Claude **sempre pergunta** se
  ja existe o numero definitivo. O sequencial e unico e controlado no Registro (`REGISTRO.md`) (nunca reaproveitar).
- Pasta da OS: numero com `/` trocado por `-` (`T001-2026`, `087-2026`). No SVN a pasta e `OS_<nnn>-<aaaa>`.
- Ao receber o numero definitivo: renomear a pasta, atualizar a ficha (`Numero anterior`) e o Registro.
- **OS sem numero de OS do contrato** (ex.: o cliente usa outro contrato e registra so no Redmine): a
  referencia e `<numero do chamado no Redmine>/<AAAA>` (ex.: `12345/2026`, pasta `12345-2026`); nos
  e-mails e no OSMIO use o nome do chamado ("OS - Manutenção Evolutiva #12345").
- **Apelido:** nome de controle interno do analista e da equipe, com duas ou tres palavras que
  identificam o assunto (ex.: `Microbacias Final`, `PSS SIGA`). E definido ao criar a OS e fica na
  ficha e no Registro. Nao substitui o numero nem o titulo e nao vai em e-mails, no Redmine ou em
  documentos para o cliente.
- Para criar uma OS use o comando **`/nova-os`** (`.claude/commands/nova-os.md`).

## Ciclo de vida (visao do analista)

O ciclo abaixo e o **do analista**. Os status do OSMIO e as situacoes do Redmine **nao** sao o nosso status
e servem so de referencia:
- **OSMIO:** controle financeiro; "Aberto" = orcamento aprovado e disponivel para execucao.
- **Redmine da OS:** controle do cliente; "Aberta" = OS aberta, mas ainda nao autorizada.

A ficha registra a **etapa** e o **marco** (o que esta acontecendo ou travando). A etapa so muda quando o
**portao** estiver cumprido, com evidencia na pasta da OS.

```
Planejamento → Preparacao Tecnica (em paralelo ao orcamento do financeiro) → Execucao → Homologacao → Conclusao → Concluida
```

| Etapa | O que o analista faz | Portao para sair (evidencias) | Artefatos | OSMIO (referencia) |
|---|---|---|---|---|
| **Planejamento** | Consulta a planilha do setor. Cadastra ou atualiza as **solicitacoes no OSMIO** e mantem a planilha atualizada. Consolida as demandas no OSMIO (titulo, descricao, criterio de aceite). Obtem o **numero definitivo** da OS (Redmine do cliente). Envia o E2 ja com esse numero | R3: e-mail do setor aprovando o escopo (resposta ao E2) | Solicitacoes e demandas no OSMIO; planilha do setor atualizada; rastreabilidade na ficha; E1 (se houver); E2 e R3 em `_Comunicacao/` | Orcando |
| **Preparacao Tecnica** | Atividade do analista **em paralelo** ao orcamento do financeiro: a OS ainda nao esta oficialmente aberta, mas nao ha motivo para ficar parado. Cria as **tarefas de homologacao** no Redmine, como subtarefas na situacao previa **Paralisado** e atribuidas ao analista. A partir do escopo aprovado, elabora a **EF** de cada demanda, as **HU** e os **prototipos**. Registra pendencias e duvidas. O risco de mudanca nas demandas e gerenciado | Orcamento aprovado pelo fiscal (R4), recebido e arquivado | Subtarefas no Redmine; EF (`EFnn-Dn`); HU e prototipos, que ficam **locais na pasta da OS** ate a entrega | Orcando → Aberto |
| **Execucao** | Acompanha o desenvolvimento e faz reunioes de alinhamento com o setor. Refina EF, HU e prototipos. Cria o **Modelo de Dados** e o script de versionamento. No final: **entrega no SVN**, **tarefas operacionais de homologacao**, deploy em homologacao, **conferencia da instalacao** e **E5** | Artefatos entregues no SVN; tarefas operacionais de homologacao (ConfigMap/Secret, Scripts e Deploy) cadastradas e atendidas; instalacao conferida; E5 enviado | Ver "Artefatos e destino" | Execucao |
| **Homologacao** | Reunioes de homologacao, cada uma com ata. Classifica cada apontamento como erro, duvida ou pedido adicional. Faz o retrabalho dos itens nao homologados | Todas as tarefas de homologacao marcadas **"Homologado"** ou **"Homologado com Ressalvas"** no Redmine pelo cliente, ou e-mail do cliente confirmando (R6). Quem homologa e o responsavel da area atendida, **nao** o fiscal | Atas; retorno do cliente em `04_Homologacao/`; R6 (opcional) | Homologacao |
| **Conclusao** | Cria as **tarefas operacionais de producao** (so depois de tudo homologado) e acompanha a implantacao | Todas as tarefas operacionais de producao **encerradas** no Redmine | Tarefas operacionais de producao; registro em `05_Producao/` | — |
| **Concluida** | Estado final | — | — | Concluida |
| **Cancelada** | — | Cancelamento formalizado e motivo registrado na ficha | — | Cancelada |

Ficam fora do nosso fluxo, por serem assuntos do financeiro: o status **Paga** do OSMIO e o anexo do
orcamento ao Redmine.

### Regras do caminho

- **Numero definitivo antes do E2:** o E2 e comunicacao oficial e deve citar o numero da OS. No OSMIO,
  que e da Tecnomapas, pode-se usar um numero temporario ate la.
- **Planilha do setor:** valorizamos o artefato e a priorizacao do cliente. A planilha e as solicitacoes
  do OSMIO devem estar sempre coerentes.
- **Orcamento e do financeiro:** o analista cria o escopo e as demandas. O financeiro orca depois da
  aprovacao do cliente e envia ao fiscal. O R4 (aprovacao do fiscal) e arquivado em `_Comunicacao/`.
- **R4 e o parecer favoravel do fiscal:** e o fator determinante. Quando o fiscal abre prazo para a CSTI e
  o setor se manifestarem, isso e praxe e nao obrigatorio: o silencio vale como concordancia. Nao registre
  essas manifestacoes como pendencia nem como condicao da etapa. Se vier manifestacao contraria nos dias
  seguintes, quem responde e o financeiro, e as justificativas pedidas entram nos artefatos de entrega.
- **Demandas congeladas depois do envio do orcamento:** enviado o orcamento ao cliente, as demandas
  (descricao, criterios de aceite, memoria de calculo e esforco) **nao sao mais alteradas** no OSMIO, no
  Redmine ou na proposta. Assim, o que se executa e o que foi orcado e aprovado. **Excecao:** o proprio
  cliente pede a alteracao (e-mail arquivado em `_Comunicacao/`); nesse caso, o financeiro reavalia o
  orcamento. Pedido novo que surgir depois (reuniao, revisao de textos, homologacao) segue um de dois caminhos:
  - **EF:** detalhamento que cabe na demanda e no orcamento aprovados (texto, rotulo, correcao, regra ja
    prevista) entra na EF e na HU, sem mexer na demanda;
  - **Backlog:** o que amplia o escopo (dado, tabela, tela ou funcionalidade nova; outro modelo de documento;
    defeito fora da demanda) vai para "Fora do escopo / proxima OS" da ficha e, quando o cliente priorizar,
    vira solicitacao de outra sprint.
  Na duvida, o analista decide e registra na ficha, com a justificativa.
- **Tarefas de homologacao so depois do escopo aprovado:** assim o fiscal nao tem por que questionar
  demandas nao aprovadas no Redmine do cliente. Ate o R4 elas ficam em **Paralisado**, atribuidas ao analista
  e nao ao cliente.
- **Desenvolvimento antes do R4** e um **risco que a equipe pode assumir**, e a decisao e do analista. O
  mesmo vale antes da aprovacao formal do escopo (ex.: o cliente aprovou, mas ainda nao formalizou).
  Condicao: o dev so comeca com a **EF** da demanda pronta. Se a EF for criada sem o R3,
  registrar o **risco** na ficha.
- **HU e opcional por demanda.** Formato *Como / quero / para* (quem, o que, para que), com cenarios BDD
  (Dado / Quando / Entao). A coluna "HU" da rastreabilidade diz se a demanda leva HU: `HU<codigo>`,
  `a criar`, `não se aplica` ou `—` (a decidir). Quando exigida, a HU deve estar conforme o desenvolvido
  na entrega.
- **Nada vai ao SVN antes da entrega:** HU, prototipos e Modelo de Dados ficam na pasta da OS e no GitLab
  da empresa (interno, `docs/OS-NNN-AAAA/`) ate o fim da Execucao, para nao gerar questionamento sobre
  documento nao concluido. A entrega no SVN acontece junto com o E5, copiando do GitLab pelo de-para de
  `contexto/GITLAB.md`.
- **GitLab da empresa:** Milestone = OS; Feature = solicitacao; PBI = demanda, com a EF na descricao; Tasks
  ligadas ao PBI para os itens Em aberto e as inconformidades; situacao pelas labels `ado::`. Detalhes,
  pastas e de-para em `contexto/GITLAB.md`.
- **O PBI so avanca:** o dev termina e passa o PBI para **Em Teste**; o analista testa e, com sucesso,
  marca **Concluido** (pronto para a entrega). Inconformidade nao faz o PBI voltar: ele fica **Em Teste** e
  ganha uma Task `INC` (Nao Iniciado → Em Desenvolvimento → Desenvolvido → Em Teste → Concluido), onde o dev
  trabalha a correcao. O PBI so vai a Concluido com todos os criterios aprovados e todas as INC concluidas.
  A entrega (E5) espera todos os PBI da OS em Concluido.
- **Prototipos:** imagem (`.png` de preferencia; `.jpg` aceito), feita como cada equipe preferir (print do
  sistema editado, Balsamiq ou outra ferramenta). O cliente nao define ferramenta nem padrao. Padrao do
  ambiente: skill `mockup-telas` (mockup fiel ao sistema, uma imagem por estado; fonte em
  `02_Documentacao/prototipos/fonte/`). Duas situacoes:
  - **A — para o dev (a que mais importa):** feito na Preparacao Tecnica ou no inicio da Execucao, antes do
    desenvolvimento; entra na EF (telas marcadas `Protótipo`) e depois na HU.
  - **B — so para entrega:** quando nao deu para fazer antes, e o print da tela final, ao fim da Execucao.
  - Em ambas, a imagem compoe a secao **Protótipos** da HU e vai ao SVN em `01-Negocio/01-Prototipo`, na
    entrega. Uma imagem pode reunir varias telas (visoes, abas, opcoes selecionadas).
  - Nome: `NN - <TELA OU ACAO>.png` (ex.: `01 - CADASTRAR SOLICITAÇÃO.png`), na ordem e com a mesma legenda
    usada na HU. Local ate a entrega: `02_Documentacao/prototipos/`. Fonte editavel (ex.: `.bmpr`) e opcional.
  - Print do sistema: **sem dados pessoais reais** (CPF, nome, endereco): use dados de teste ou mascare.
- **Modelo de Dados:** criado na Execucao e **obrigatorio** para tabelas novas ou alteradas; para tabelas
  so consultadas, e opcional. Vai ao cliente na entrega para homologacao. E **por OS**: um HTML navegavel
  so com as tabelas da OS (skill `modelo-dados`), em `03-BancoDados/01 - ModeloDados/`. Nao informa o que
  mudou (a justificativa esta na HU, no orcamento e na Memoria de Calculo), entao pode ir mesmo sem mudanca
  significativa, para documentar o passivo. O modelo "geral"
  (SchemaSpy por schema, em `Modelo_de_Dados_do_SIGA`) so e gerado quando o cliente pedir, fora da OS.
- **Documentacao do banco (COMMENT ON):** objetos novos ou alterados ja vem com `COMMENT ON TABLE/COLUMN`
  no proprio script de criacao/alteracao. Para o passivo, a OS pode levar o script
  `NN-DOCUMENTAR_BANCO-DE-DADOS-OS<nnn>.sql`, so com comentarios, coerentes com a HU.
- **A EF nunca e citada** em entregavel, script, e-mail ou documento para o cliente: e interna. Fale da HU.
- **Toda versao leva script:** no minimo, o script de versionamento.
- **Script de versionamento** em toda versao (skill `script-versionamento`, o mesmo modelo da garantia):
  - **homologacao** (fim da Execucao): sem numero de versao, identificada por modulo e nome da versao;
  - **producao** (Conclusao): com o numero `x.y.z`, gerado so para a producao.
  - O changelog e curto: `[#<tarefa>] <o que mudou>`, um item por demanda (ou unindo demandas da mesma
    funcionalidade, com todos os numeros), sempre com o **numero da tarefa de homologacao no Redmine**, para
    o cliente rastrear de onde veio cada mudanca. E o mesmo texto do E5.
- **Durante a execucao o orcamento nao muda.** Ideia nova que nao cabe no custo vira nova solicitacao,
  para outra OS, e e anotada na ficha em "Fora do escopo / proxima OS".
- **Item nao homologado nao altera a demanda**, que ja foi orcada e aprovada: e retrabalho ate atender a
  expectativa do cliente. Ele volta a Execucao so para a correcao, sem reiniciar o ciclo. Registrar cada
  reuniao (ata em `_Comunicacao/`) e o que foi ajustado no historico da ficha.
- **"Homologado com Ressalvas" conta como homologado** para o portao da Homologacao e nao trava a
  Conclusao. Cada ressalva e registrada na ficha e classificada como os outros apontamentos: erro vira
  correcao (Task INC ligada ao PBI), duvida se esclarece e pedido adicional vai para "Fora do escopo /
  proxima OS".
- **Garantia:** problema achado depois da producao e tratado em garantia (skill `garantia`). Nao reabre
  a OS nem impede a conclusao.
- **Teste interno antes do E5:** o analista testa as demandas com a skill `teste-demandas` (codigo da
  branch comparado com a `master`, operacao do sistema, ou ambos) e guarda o relatorio em
  `03_Desenvolvimento/testes/`. Falha vira inconformidade (Task no GitLab ligada ao PBI) e volta ao dev
  antes da entrega. Coluna "Branch/MR" da ficha no formato
  `projeto: branch`. Ainda em discussao: regressao (o que retestar alem das demandas).
- **Em discussao:**
  - codigo-fonte no SVN: o MR e responsabilidade do dev, que envia o link para o Redmine.

### Artefatos e destino

| Artefato | Quem | Etapa | Destino |
|---|---|---|---|
| Solicitacoes e demandas | Analista | Planejamento | OSMIO (+ planilha do setor) |
| E1 a R6 e atas | Analista, setor e fiscal | todas | `_Comunicacao/` → SVN na entrega |
| Tarefas de homologacao | Analista | Preparacao Tecnica | Redmine (subtarefas da OS) |
| **EF — Especificacao Funcional**: `EFnn-Dn`, uma por demanda; skill `especificacao-funcional` | Analista | Preparacao Tecnica → Execucao | **Interna, nao vai ao cliente.** Descricao do PBI no GitLab; rascunho em `03_Desenvolvimento/` |
| Itens Em aberto da EF e inconformidades dos testes | Analista | Preparacao Tecnica → Execucao | **Internos.** Tasks no GitLab ligadas ao PBI |
| HU | Analista | Preparacao Tecnica → Execucao | Local e GitLab (`HU/`) → SVN na entrega |
| Prototipos (imagem; A: para o dev, antes do desenvolvimento; B: print da tela final) | Analista | Preparacao Tecnica → Execucao | EF (A) e HU; local e GitLab (`Prototipos/`) → SVN na entrega (`01-Negocio/01-Prototipo`) |
| Modelo de Dados (HTML por OS; skill `modelo-dados`) | Analista | Execucao | Local e GitLab (`BancoDados/ModeloDados/`) → SVN na entrega (`03-BancoDados/01 - ModeloDados`) |
| Script de documentacao do banco (`COMMENT ON`, passivo) | Analista | Execucao | GitLab (`BancoDados/ScriptSQL/`) → SVN na entrega (`03-BancoDados/02 - ScriptSQL`) |
| Documento de API (Integracao) e ADR, **quando solicitados** ao dev | Dev | Execucao | SVN na entrega |
| Script de versionamento e scripts SQL | Dev e analista | Execucao | SVN na entrega |
| Legislacao e outras referencias de requisito | Analista | todas | Local e GitLab (`Referencias/`) → SVN na entrega |
| Glossario do dominio (cresce a cada OS) | Analista | todas | GitLab (`docs/glossario.md`); nao vai ao SVN |
| Tarefas operacionais de homologacao: ConfigMap/Secret, Scripts e Deploy (equipes de banco e de arquitetura do cliente) | Analista | fim da Execucao | Redmine (relacionadas a OS) |
| Tarefas operacionais de producao: MR na master, ConfigMap/Secret e Scripts | Analista | Conclusao | Redmine (relacionadas a OS) |

### Checklist do portao

A ficha tem um bloco **Portao**, com poucos itens por etapa. Cada item fica `[x]`, `[ ]` ou `N/A`. Nao e
exaustivo: serve para nao esquecer o que trava a mudanca de etapa.

### Impedimento (suspensao extraordinaria)

Uma OS pode ficar **impedida em qualquer etapa** por uma situacao extraordinaria, **fora do controle do
analista**, que em geral sobe a Diretoria (ex.: o fiscal suspende a abertura de OS ate sair um aditivo do contrato; o cliente muda a
prioridade; falta ambiente; depende de outro orgao ou sistema). O impedimento **nao e uma etapa**: a OS
mantem a etapa › marco em que estava e, quando o impedimento e removido, **retoma o caminho desse ponto**.

- **Registro na ficha:** campo `Impedimento` com motivo, desde (data), quem determinou, evidencia
  (e-mail em `_Comunicacao/`) e o que remove o impedimento. Sem impedimento: `—`. Tambem uma pendencia
  `- [ ]` para a remocao e uma linha no historico.
- **No Registro de OS:** a coluna "Etapa › marco" comeca com `IMPEDIDA (<motivo curto>, desde dd/mm) —`.
- **OSMIO e Redmine nao mudam por isso:** o status nesses sistemas e gerenciado por outro caminho.
  No nosso controle so se registra e se acompanha.
- **Papel do analista:** buscar resolver e remover o impedimento, acionando quem pode resolver
  (diretoria, GP, gestores, fiscal, setor). Cada acao vai para o historico (data, com quem, resultado).
- Enquanto impedida, pode-se adiantar o que nao depende do impedimento (HU, prototipo, analise), salvo
  se o proprio impedimento proibir.
- **Remocao:** evidencia de que o motivo acabou (ex.: e-mail do fiscal liberando), arquivada em
  `_Comunicacao/`; o campo volta a `—` e o historico registra a data. Se o impedimento encerrar a OS,
  ela vai para **Cancelada**, com o motivo.

## Ferramenta de chamados do cliente

O chamado da OS, as tarefas de homologacao e as operacionais ficam na ferramenta do cliente.
Endereco, tipos de tarefa e estrutura: `perfis/<perfil>/PERFIL.md` (perfil em `contexto/ANALISTA.md`).
Passo a passo: skill `redmine` (perfil SEMA).

## E-mails protocolares

Duas letras: **E = ENVIAR** (o analista prepara o rascunho e envia) e **R = RESPOSTA** (evidencia que chega
do cliente; o analista monitora e arquiva). A numeracao e unica e segue a ordem do fluxo.

| Codigo | Tipo | O que e | Para / de quem | Marca |
|---|---|---|---|---|
| E1 | ENVIAR | Formalizar Solicitacao (inclusao ou alteracao numa solicitacao; texto livre, citando a OS em planejamento) | Para o responsavel da area da OS | — (quando houver) |
| E2 | ENVIAR | Solicitar aprovacao do escopo (demandas consolidadas, com o numero definitivo da OS) | Para o setor | — |
| R3 | RESPOSTA | Receber aprovacao do escopo (resposta ao E2) | Do setor | Fim do Planejamento · inicio da Preparacao Tecnica |
| R4 | RESPOSTA | Receber aprovacao do orcamento | Do fiscal | Fim da Preparacao Tecnica |
| E5 | ENVIAR | Entrega para homologacao (versao instalada e conferida; artefatos no SVN) | Para o setor | Fim da Execucao · inicio da Homologacao |
| R6 | RESPOSTA | Receber aprovacao da homologacao (ou todas as tarefas "Homologado" ou "Homologado com Ressalvas" no Redmine) | Do cliente | Fim da Homologacao · inicio da Conclusao |

O Claude gera **rascunhos** (no Gmail ou em arquivo); quem revisa e envia e o analista.
O e-mail enviado/recebido e salvo em `_Comunicacao/` como evidencia do portao.

## Estrutura da pasta da OS

```
Ordens de Servico/
  Ordemdeservico.md          <- este arquivo
  T001-2026/
    OS.md                    <- ficha (modelo abaixo)
    _CAIXA_DE_ENTRADA/       <- documentos nao organizados (padrao, sempre existe)
    01_Demandas/             <- solicitacoes do setor, estimativas de esforco, demandas consolidadas
    02_Documentacao/         <- HU, prototipos, Modelo de Dados (publicados no GitLab; SVN so na entrega)
    03_Desenvolvimento/      <- rascunho da EF por demanda (EFnn-Dn; publicada no PBI do GitLab), notas tecnicas, scripts SQL, configmap/secret
    04_Homologacao/          <- roteiros, evidencias, retorno do cliente
    05_Producao/             <- implantacao em producao
    _Comunicacao/            <- e-mails e atas (todas as etapas)
```

- `_CAIXA_DE_ENTRADA` nasce com a OS (com `.gitkeep`); as demais pastas sao criadas no primeiro documento.
- Triagem: o Claude le cada documento, propoe destino e nome, move e registra no indice da ficha.
  Documento de outra OS fica na caixa com observacao.
- Nome de arquivo: `AAAA-MM-DD-tema-curto.ext` (data do documento; sem ela, de recebimento).
  Revisoes (ex.: estimativas) mantem o sufixo `-R<n>`.
- Entregaveis (HU, prototipos, Modelo de Dados, scripts, documento de API, ADR, atas, e-mails, legislacao)
  vao para o SVN do cliente **uma vez, no fim da Execucao**, junto com o E5, conforme `contexto/SVN.md`,
  copiados do GitLab pelo de-para de `contexto/GITLAB.md`. A EF e as Tasks nao vao ao SVN.

## Modelo da ficha `OS.md`

```markdown
# OS <numero> — <titulo>

| Campo | Valor |
|---|---|
| Numero | T00n/AAAA (temporario) |
| Apelido | duas ou tres palavras (controle interno) |
| Numero anterior | — |
| Redmine da OS | — |
| OSMIO | — |
| Tipo | Manutencao Evolutiva / Sustentacao |
| Sistema (OSMIO) | SIGA / SIGA SUGF / SIGA PSS / SIGA SUIMIS / SIGA SURH / INVENTARIO FLORESTAL / Integracao Manual SINAFLOR |
| Superintendencia | SIGLA (principal); outras atendidas: — |
| Sprint | SPRINT<n> (n-esima entrega do modulo) |
| Projetos afetados | — |
| Etapa | Planejamento › <marco> |
| Impedimento | — (motivo; desde; quem determinou; evidencia; o que remove) |
| Inicio / fim previstos | — |
| Estimativa de esforco | — (opcional: versao, horas) |
| Orcamento aprovado (R4, fiscal) | — (data do e-mail) |
| Riscos assumidos | — (ex.: EF ou desenvolvimento antes do R3/R4; decisao do analista, data) |

## Portao
<!-- so a etapa atual e a proxima; cada item [x], [ ] ou N/A -->
- Planejamento: [ ] solicitacoes no OSMIO e planilha atualizadas · [ ] numero definitivo · [ ] E2 enviado · [ ] R3 escopo aprovado
- Preparacao Tecnica: [ ] tarefas de homologacao (Paralisado) · [ ] EF por demanda · [ ] HU/prototipos · [ ] R4
- Execucao: [ ] Modelo de Dados · [ ] script de versionamento · [ ] teste interno · [ ] entrega no SVN · [ ] operacionais de homologacao · [ ] instalacao conferida · [ ] E5
- Homologacao: [ ] todas "Homologado" ou "Homologado com Ressalvas" (ou R6)
- Conclusao: [ ] operacionais de producao encerradas
## Escopo
## Demandas e rastreabilidade
| Demanda | Solicitacoes (planilha/OSMIO) | Redmine homologacao | EF | HU (`HU<codigo>` / `a criar` / `não se aplica` / `—`) | Branch/MR | Homologado |
## Lista de implantacao (homologacao = producao)
| Projeto | Tipo (script/configmap/secret/MR) | Item | Redmine homolog | Redmine producao |
## Fora do escopo / proxima OS
## Pendencias
## Documentos
## Historico
```

## Pedidos de melhoria para o OSMIO

Lista priorizada em 3 ondas (18 pedidos) em [`pedidos-melhoria-osmio.md`](pedidos-melhoria-osmio.md);
versao para compartilhar com a Tecnomapas: https://claude.ai/artifact/GV9Nz867sqHSDweHqVaRbb

## Registro de OS

O Registro (uma linha por OS, proximo numero temporario livre) fica em [`REGISTRO.md`](REGISTRO.md): e do
analista e nao vai para o seed.
