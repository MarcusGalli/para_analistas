# Processo de release do seed para_analistas

> Como levar ao seed o que um repositorio de analista criou, gerando uma nova versao. Feito pela
> primeira vez na v0.1 (2026-12). Repita a cada versao; ajuste este roteiro se algo mudar.

## Versao
- Formato `MAJOR.MINOR` (`0.1`, `0.2`…; `1.0` quando o fluxo estiver estavel para todos).
  `MINOR` = novas skills/regras/integracoes; `0.1.1` so para correcao pontual.
- O seed guarda a versao em `VERSION` e o historico em `CHANGELOG.md`; cada versao tem a tag `vX.Y`
  no `main` do seed.

## Papeis
- **Repositorio de origem:** o do analista onde a melhoria nasceu (prototipo).
- **Seed:** `MarcusGalli/para_analistas` (remoto `seed`). O dono do seed revisa e aprova o PR.

## Durante o trabalho (continuo)
1. O que e geral vai para `.claude/`, `ferramentas/`, `plugins/`, regras; o que e do cliente vai
   para `perfis/<cliente>/`; o que e do analista ou de uma OS fica em `contexto/` ou na pasta da OS.
2. Toda criacao/mudanca geral entra em `contexto/PARA_O_SEED.md` (tabela "Vai para o seed").

## No dia da release
1. **Inventario** — revisar `PARA_O_SEED.md` e o `git log vANTERIOR..HEAD` da origem
   (`git log --oneline -- .claude ferramentas plugins perfis "Ordens de Serviço/Ordemdeservico.md"`).
2. **Limpeza na origem** — resolver "A fazer antes da migracao": sem numeros reais (OS, chamados,
   nomes de pessoas, e-mails), sem dados de `contexto/` preenchidos, sem segredos.
   Conferir: `git grep -nE "[0-9]{3}/20[0-9]{2}|@[a-z]+\.(com|gov)" -- .claude perfis plugins ferramentas`.
3. **Branch no seed** — clone limpo do seed numa pasta temporaria; `git switch -c release/X.Y`.
4. **Copia seletiva** (nunca merge do repositorio do analista: ele carrega OS e dados) — copiar os
   itens do inventario; modelos de `contexto/` vao **vazios**.
5. **Documentar** — `VERSION`, entrada no `CHANGELOG.md` (base: um `HISTORICO-vA-vB.md` escrito na
   origem), README/PRIMEIROS_PASSOS e o guia do analista atualizados; `/iniciar` com os passos novos.
6. **Testar** — num diretorio vazio: clonar o branch, rodar `/iniciar` do zero, abrir uma OS de
   teste com `/nova-os`, conferir que as skills aparecem e o painel instala.
7. **PR** `release/X.Y` → `main` no seed, com o CHANGELOG no corpo. Merge pelo dono do seed.
8. **Tag** — `git tag -a vX.Y -m "para_analistas X.Y"` no merge; `git push seed vX.Y`.
9. **Fechar na origem** — limpar a tabela do `PARA_O_SEED.md` (o que foi) e registrar a versao.

## Como um projeto recebe a versao nova
Repositorios criados pelo `/iniciar` tem o seed como remoto `seed`:
```
git fetch seed --tags
git merge vX.Y
```
Conflitos costumam ser so em `contexto/` (fichas do projeto): manter a versao do projeto. Depois,
rodar `/iniciar` para aplicar passos novos (ele so completa o que falta). O repositorio de origem,
cuja historia divergiu, nao faz merge: ja tem tudo.
