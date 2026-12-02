# Guia do analista — para_analistas 0.1

Para quem ja conhece o fluxo de OS do cliente e quer conduzi-lo com o Claude. Mostra o que o projeto
cobre, como montar o seu ambiente e qual skill usar em cada etapa.

## O que o projeto cobre

| Area | O Claude faz | Voce faz |
|---|---|---|
| Codigo-fonte | Le os projetos em `.projetos/`, localiza telas e regras e investiga o impacto de cada demanda | Decide; commits nos projetos so se voce pedir |
| Bancos | Consultas so de leitura (`ferramentas/db.py`), fichas dos schemas | Preenche `.secrets/bancos.toml` |
| OS de ponta a ponta | Cria a pasta e a ficha, faz a triagem do que chega, consolida as demandas, informa a situacao | Aprova cada passo, conversa com o setor |
| OSMIO | Cadastra a Solicitacao, a OS e as Demandas pelo navegador | Faz o login |
| Redmine do cliente | Cria as tarefas de homologacao e as operacionais, acompanha as situacoes | Faz o login, confere |
| E-mails | Rascunhos E1/E2/E5 no Gmail e leitura das respostas (R3, R4, R6) | Revisa e envia |
| Documentos | EF interna, HU (.docx), prototipo (mockup + PNG), Modelo de Dados, script de versao | Aprova; `svn commit` so com o seu OK |
| GitLab da empresa | PBI com a EF, Tasks de Em aberto e de inconformidade | — |
| Teste | Confere as demandas pelo codigo e operando o sistema; registra as inconformidades | Decide se aceita |
| Painel | Painel ao lado do chat com as OS, a fase de cada uma, as pendencias e botoes por fase | — |

Regras que o Claude segue sempre: nunca le segredos, so consulta banco com leitura, nunca envia
e-mail nem faz commit no SVN sem o seu OK, e dado do cliente nao vai para `.claude/`.

## 1. Criar o seu repositorio

```powershell
git clone https://github.com/MarcusGalli/para_analistas.git analistas
```

Abra a pasta no Claude Code (Desktop, aba Code) e digite `/iniciar`. Na **etapa 0**, o Claude:
1. pergunta se a sua equipe ja tem um repositorio criado a partir do seed (se sim, voce clona esse);
2. se nao tem, cria `analistas-<sigla>` (privado) na sua conta ou organizacao e deixa o seed como
   remoto `seed`, para receber as versoes novas.

## 2. O `/iniciar`

Uma pergunta por vez. Pode rodar de novo quando quiser: ele so completa o que estiver faltando.

| Etapa | O que verifica ou configura |
|---|---|
| 0 | Repositorio do projeto (a partir do seed) |
| 1 | Ferramentas: git, uv, svn, node, gh |
| 1a | `contexto/ANALISTA.md` (nome, conta de trabalho) e **perfil do cliente** (`perfis/sema`): copia as fichas-modelo, cria o Registro de OS e o `TESTES.md` |
| 1b | Contas: Gmail da conta de trabalho, OSMIO, Redmine e planilha do setor (o login e seu) |
| 2 | Projetos em `.projetos/` e as fichas deles |
| 3 | SVN em `.SVN/` e a estrutura das pastas da OS |
| 4 | Bancos: testa cada apelido e preenche as fichas |
| 5 | Skills e plugins, incluindo o **painel das OS** |
| 6 | Resumo com o que ficou pendente |

## 3. O fluxo da OS

Regras completas em `Ordens de Serviço/Ordemdeservico.md`. Cada etapa termina num **portao** com
evidencia (e-mail ou situacao no Redmine), guardado na pasta da OS.

```
Planejamento ──E2/R3──► Preparacao Tecnica ──R4──► Execucao ──E5──► Homologacao ──R6──► Conclusao ──► Garantia
```

| Etapa | O que acontece | Peca ao Claude / skill |
|---|---|---|
| Abrir | Pasta, ficha `OS.md`, caixa de entrada, linha no Registro | `/nova-os` |
| Planejamento | Solicitacoes da planilha → demandas (descricao, criterio, memoria de calculo) → OSMIO → E2 | `consolidar-demandas`, `osmio`, `emails-protocolares` |
| Preparacao Tecnica | Escopo aprovado (R3); orcamento feito pelo financeiro; EF para os devs; tarefas de homologacao no Redmine; aprovacao do fiscal (R4) | `especificacao-funcional`, `mockup-telas`, `redmine` |
| Execucao | Devs desenvolvem; voce testa; HU, Modelo de Dados e script de versao; deploy em homologacao; E5 | `teste-demandas`, `hu`, `modelo-dados`, `script-versionamento`, `redmine`, `emails-protocolares` |
| Homologacao | Setor homologa no Redmine ("Homologado" ou "com Ressalvas") = R6 | `situacao-os`, `triagem` |
| Conclusao | MR na master, scripts e configmap em producao | `redmine` |
| Garantia | Bug que chega pela planilha: garantia ou sustentacao? | `garantia` |
| A qualquer momento | "O que chegou?" / "Como esta a OS X?" | `triagem`, `situacao-os`, painel |

Regras que valem sempre:
- Depois do orcamento enviado, as demandas ficam congeladas; pedido novo vai para a EF ou para o backlog.
- `develop` nao conta como entrega: a entrega formal e na release (homologacao).
- A EF e interna: nunca e citada para o cliente; para fora, fale da HU.
- Uma OS suspensa (por exemplo, aguardando aditivo) aparece como **IMPEDIDA**, com o motivo e a data.

## 4. Perfil do cliente

Tudo o que e da SEMA-MT (Redmine, modelos .docx e de e-mail, estrutura do SVN, versionamento do SIGA,
regra do R4) fica em `perfis/sema/`. As skills sao as mesmas para qualquer cliente; outro cliente =
outra pasta em `perfis/`.

## 5. Versoes

O seed tem versao (`VERSION`, `CHANGELOG.md`, tags `vX.Y`). Para trazer uma versao nova:

```powershell
git fetch seed --tags
```
```powershell
git merge v0.1
```

Depois rode `/iniciar` para os passos novos. Para propor uma melhoria ao seed, registre-a em
`contexto/PARA_O_SEED.md`; o processo esta em `docs/RELEASE.md`.
