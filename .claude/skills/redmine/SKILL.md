---
name: redmine
description: Opera o Redmine do cliente (SEMA) para uma Ordem de Servico (OS) — cria as Tarefas de Homologacao como subtarefas do chamado da OS a partir das demandas do OSMIO, abre as tarefas operacionais (scripts, configmap/secret, merge na master) relacionadas a OS, e le a situacao da homologacao. Pelo navegador (o Redmine nao tem API) e pelos avisos por e-mail. Use quando o analista pedir para abrir, cadastrar ou conferir tarefas no Redmine, ou quando a OS chegar a etapa de Redmine do fluxo.
---

> **Perfil SEMA.** Esta skill segue os padroes da SEMA-MT (`perfis/sema/PERFIL.md`). Para outro
> cliente, confira o perfil em `contexto/ANALISTA.md` e use os modelos de `perfis/<perfil>/`.

# Redmine do cliente

Endereco, rede e avisos: `contexto/ANALISTA.md`. Regras do fluxo: `Ordens de Serviço/Ordemdeservico.md`
(secao Redmine). O Redmine **nao tem API**: use o navegador embutido; o login e do analista (nunca digite
senha). Leitura, navegacao e preenchimento sem perguntar; **gravar** (criar/editar tarefa, relacao,
situacao) so depois de **um OK do analista para o lote** — e entao faca o lote inteiro sem parar.

## Estrutura (como a SEMA usa)

```
Demanda Funcional  (PLANO DE PROJETO DO SIGA <SIGLA>)          ← da SEMA
  └ Orcamento "Orçamento da OS Nº ..."  (pode existir)          ← da SEMA
      └ OS - Manutenção Evolutiva #<n>  "Ordem de Serviço Nº. ..."   ← criado pela SEMA (numero na ficha)
          ├ subtarefa: Tarefa Homologação  "NN-[Ator][Modulo] <titulo da demanda>"   ← analista, 1 por demanda
          ├ relacionada: Tarefa operacional "[HOMOLOGAÇÃO] Executar scripts da OS<nnn>/<aaaa> SPRINT <n>"
          ├ relacionada: Tarefa operacional "[HOMOLOGAÇÃO] Configmap/Secret ..."
          ├ relacionada: Tarefa operacional "Promoção da versão para HOMOLOGACAO – SIGA Versão OS <nnn>-<aaaa> - <Módulo> - <SIGLA>"
          ├ relacionada: Tarefa operacional "Promoção da versão para PRODUÇÃO – SIGA Versão <x.y.z> OS <nnn>-<aaaa> - <Módulo> - <SIGLA>"
          ├ relacionada: Implantar Script de Banco "[PRODUÇÃO] Execução de script da versão <x.y.z> <SIGLA>"
          └ relacionada: Tarefa de Versionamento (projeto "CONTROLE DE VERSÕES DO SIGA EM PRODUÇÃO") ← da SEMA
```

Tarefas de homologacao sao **subtarefas** (campo Tarefa pai). Operacionais sao **relacionadas**
("relacionado a"), nunca subtarefas.

## 1. Tarefas de Homologacao (uma por demanda do OSMIO)

Quando: na **Preparacao Tecnica**, logo depois do **escopo aprovado** (R3), sem esperar o
orcamento. Nunca antes da aprovacao do escopo: o fiscal pode questionar demandas nao aprovadas no Redmine.
Antes, confira no chamado da OS se a subtarefa ja existe (secao Subtarefas).

Na OS → Subtarefas → **Adicionar** abre `/projects/<projeto>/issues/new?issue[parent_issue_id]=<OS>&issue[tracker_id]=<...>`.
Troque o tipo para **Tarefa Homologação** (no Redmine da SEMA, `tracker_id=53`; confira na lista). Campos:
- **Título:** `NN-[Ator][Modulo] <Assunto da demanda>` — NN = numero da demanda com 2 digitos (D1 → `01`);
  Ator = quem usa (`Servidor` = servidor da SEMA, `Usuário` = requerente externo, `Sistema` = processamento
  interno); Modulo = funcionalidade/tela curta. Ex.: `01-[Servidor][Regras GEO] Configuração da validação ...`.
- **Descrição** (Textile do Redmine): a **Descricao** da demanda e, em seguida, `*Critérios de Aceite:*` com
  um item por linha (`* <criterio>`) — **o mesmo texto** dos criterios da demanda (e da HU, se houver).
  Nao copiar memoria de calculo, frentes de esforco nem complexidade.
- **Setor** e **Solicitante** (campos personalizados de texto, `issue[custom_field_values][56]` e `[88]`
  no Redmine da SEMA; confira os ids pelo rotulo): **sempre preencher** com o setor da OS e o
  responsavel do setor, conforme `contexto/SUPERINTENDENCIAS.md` (campos "Setor no Redmine" e
  "Responsavel"). Sem a informacao na ficha, copie o formato das Tarefas Homologação anteriores do
  mesmo projeto e confirme com o analista antes de gravar.
- **Situação:** **"Paralisado"** enquanto o orcamento nao for aprovado (R4). Com o R4, edite cada tarefa
  para **"Em execução"** (a opcao so aparece na edicao, a partir de "Paralisado"). Nunca deixe "Em Homologação" (e o padrao do formulario de criacao): ela so muda para "Em Homologação" na entrega para
  homologacao (E5) — a reatribuicao a quem homologa e feita pelo analista.
- **Atribuído para:** **sempre o analista** (`<< mim >>`), em toda tarefa que o Claude criar ou alterar
  (homologacao e operacional). O analista valida e ele mesmo atribui ao cliente; o Claude nunca atribui ao
  cliente nem a CTI.
- **Tarefa pai:** o numero do chamado da OS (ja vem preenchido). Demais campos em branco, salvo orientacao.
- Botao **Criar e continuar** entre as demandas; **Criar** na ultima.

Registre o numero de cada tarefa na coluna "Redmine homologacao" da rastreabilidade da `OS.md`.

## 2. Tarefas operacionais (relacionadas a OS)

Homologacao (antes do E5) e producao (depois de tudo homologado): scripts de banco, configmap/secret,
merge na master. Novo chamado no **mesmo projeto** da OS, tipo **Tarefa operacional** (ou **Implantar
Script de Banco** para script de producao); titulo com o ambiente entre colchetes (ver estrutura);
descricao curta ("Executar os scripts anexos em ambiente de HOMOLOGAÇÃO" + "Referente a Ordem de Serviço
Nº ..."), anexos (scripts `.sql`). Depois, no chamado novo → Tarefas relacionadas → **Adicionar** →
"relacionado a" → numero da OS.
- Scripts: sempre com o **schema proprietario explicito** nos objetos (a CTI ja devolveu script por isso)
  e o mesmo pacote para homologacao e producao (lista de implantacao da ficha).

### Deploy em homologacao e em producao (promocao da versao)

Modelos em [`perfis/sema/modelos/redmine/deploy-homologacao.md`](../../../perfis/sema/modelos/redmine/deploy-homologacao.md) (fim da Execucao) e
[`perfis/sema/modelos/redmine/deploy-producao.md`](../../../perfis/sema/modelos/redmine/deploy-producao.md) (Conclusao, depois de tudo homologado) — siga literalmente.
- Tipo **Tarefa operacional**, relacionada a OS. **Atribuido para o analista**; depois de avaliar, ele
  atribui a CTI (nao atribua direto a CTI).
- Assunto: `Promoção da versão para HOMOLOGACAO – SIGA Versão OS <nnn>-<aaaa> - <Módulo> - <SIGLA>` ou
  `Promoção da versão para PRODUÇÃO – SIGA Versão <x.y.z> OS <nnn>-<aaaa> - <Módulo> - <SIGLA>`.
- Producao difere so em: numero da versao (da Tarefa de Versionamento) no assunto e na descricao, e o
  terceiro criterio de aceite ("acompanhamento e suporte" em vez de "testes funcionais"). MRs na master.
- Descricao: para **cada projeto**, nome, versao e link do MR (informados pelo dev; os mesmos do campo
  PROJETOS do script de versionamento), mais os criterios de aceite fixos. Pode levar uma orientacao,
  lembrete ou instrucao especifica, mas nunca sem projeto, versao e link do MR.
- Faltando MR ou versao de algum projeto: pergunte ao dev antes de criar.

## 3. Acompanhar

Pelo **Gmail** (avisos de `redmine@...`): situacao das subtarefas — Em Homologação, Homologado,
Homologado com Ressalvas, Reprovado, Paralisado — e retorno das operacionais (Resolvido). O cliente marca
cada criterio como "atendido" no historico e anexa imagens. Leve o resultado para a ficha (coluna
"Homologado", pendencias) com a skill `triagem`. "Reprovado" = retrabalho sem mudar a demanda.
"Homologado com Ressalvas" conta como homologado (nao trava a Conclusao); cada ressalva vai para a ficha
e e classificada como erro (Task INC), duvida ou pedido adicional (backlog).

## Dicas de automacao

- Os formularios sao HTML comum: `form_input` nos campos (`issue[subject]`, `issue[description]`,
  `issue[tracker_id]`, `issue[status_id]`, `issue[assigned_to_id]`, `issue[parent_issue_id]`); trocar o
  tipo recarrega o formulario — troque o tipo primeiro (ou use `issue[tracker_id]` na URL).
- Confira o resultado abrindo o chamado da OS (lista de Subtarefas/Relacionadas).
