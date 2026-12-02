# Perfil de cliente: SEMA-MT

> Tudo o que e especifico da SEMA-MT e nao do fluxo de OS da Tecnomapas. As skills e as regras
> (`Ordens de Serviço/Ordemdeservico.md`) leem este arquivo quando `contexto/ANALISTA.md` tem
> `Perfil: sema`. Outro cliente: copie esta pasta para `perfis/<cliente>/` e troque o conteudo.

## Cliente e contrato

| Campo | Valor |
|---|---|
| Orgao | SEMA-MT — Secretaria de Estado de Meio Ambiente de Mato Grosso |
| Contrato | 071/2024 - FUNADIF (algumas OS correm em outro contrato: referencia = numero do chamado no Redmine) |
| Sistema principal | SIGA (Sistema Integrado de Gestao Ambiental), microsservicos — ficha em `contexto/PROJETOS.md` |
| TI do cliente | CTI/SEMA: Redmines operacionais, fiscalizacao, merge na master |
| Setores | Superintendencias (SUGF, SURH, SUIMIS...) — cadastro em `contexto/SUPERINTENDENCIAS.md` |
| Remetente do Redmine | `redmine@sema.mt.gov.br` (avisos por e-mail; busca no Gmail) |
| Documentacao | SVN `http://andira.sema.mt.gov.br/svn/SIGA/` — estrutura em `contexto/SVN.md` (referencia em `referencia/SVN.md` deste perfil) |

## Regras do cliente

- **R4 = parecer do fiscal.** A aprovacao do fiscal cumpre o portao; prazo dado a CSTI/setor nao e
  pendencia (silencio = concordancia).
- **Homologacao:** "Homologado" ou "Homologado com Ressalvas" nas tarefas do Redmine cumpre o R6.
- **Branches do SIGA:** `develop` e rascunho; entrega formal na `release` (homologacao), depois `master`.
  Feature: `TECNOMAPAS/feature/<os>-<descricao>`.
- **Versionamento:** INSERT em `SIGA2_PORTAL.VERSAO_SISTEMA` — skill `script-versionamento`.

## Skills que valem so para este perfil

| Skill | Por que e da SEMA |
|---|---|
| `redmine` | Redmine da SEMA, sem API, via navegador |
| `hu` | Modelo .docx da SEMA (`modelos/hu/`) |
| `emails-protocolares` | Textos E2/E5 no padrao da SEMA (`modelos/emails/`) |
| `script-versionamento` | Tabela de versao do SIGA |
| `garantia` | Aba Sustentacao da planilha da SEMA |

## Modelos

- `modelos/hu/` — HU SIGA, Historia de Usuario, Documento de Integracao, Correcoes e FIX, ADR (.docx)
- `modelos/emails/` — E2 (aprovacao de escopo), E5 (entrega para homologacao)
- `modelos/redmine/` — Deploy em homologacao e em producao

## Redmine (sem API — uso via navegador)

Endereco (rede interna): `http://redmine/issues/<numero>`. O chamado da OS e do tipo
"OS - Manutencao Evolutiva" (ou Sustentacao) e seu numero vai no campo `Redmine da OS` da ficha.

```
Redmine da OS (criado pela SEMA, numero definitivo)
  ├─ subtarefa: Tarefa de Homologacao (uma por demanda: titulo, descricao, criterio de aceite)
  │     criada na Preparacao Tecnica, em Paralisado e atribuida ao analista ate o R4
  ├─ relacionada: Operacional — configmap/secret em homologacao   ┐
  ├─ relacionada: Operacional — scripts em homologacao            ├ fim da Execucao
  ├─ relacionada: Operacional — deploy em homologacao             ┘ (dev ou SEMA, conforme o projeto)
  ├─ relacionada: Operacional — merge request na master           ┐
  ├─ relacionada: Operacional — configmap/secret em producao      ├ Conclusao (so depois de tudo homologado)
  └─ relacionada: Operacional — scripts em producao               ┘
```

- Tarefas de homologacao: **subtarefas**. Tarefas operacionais: **relacionadas**, nunca subtarefas.
  A SEMA tem equipes separadas de banco e de arquitetura; por isso ConfigMap/Secret, Scripts e Deploy
  sao tarefas distintas.
  Passo a passo (campos, titulos, situacoes): skill `redmine`.
- Da demanda, copiar so titulo, descricao e criterio de aceite (sem esforco e memoria de calculo).
- O que foi aplicado em homologacao (scripts, configmap/secret) tem de ser **o mesmo** pedido para
  producao: conferir pela lista de implantacao da ficha.

