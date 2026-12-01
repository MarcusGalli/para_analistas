# Teste das demandas — OS <nnn>/<aaaa> — Rodada R<nn>

- **Rodada:** R<nn> — <AAAA-MM-DD HH:MM> (anterior: R<nn-1> de <data>, ou "primeira")
- **Demandas:** <codigo — titulo> (uma por linha)
- **Tipo:** <codigo | operacao | ambos>
- **Codigo:** <projeto>: `<branch>` @ `<hash curto>` comparada com `<base>` (<n> commits)
- **Desde a rodada anterior:** <commits novos e criterios que mudaram de resultado, ou "—">
- **Ambiente:** <desenvolvimento | homologacao | producao> — <endereco> — versao instalada: <versao>
- **Resultado geral:** <Sucesso | Falha | Parcial> — <n> de <total> criterios com sucesso

## Resumo

| Demanda | Criterio | Codigo | Operacao | Observacao |
|---|---|---|---|---|
| <codigo> | C1 — <criterio resumido> | Atendido | Sucesso | |
| <codigo> | C2 — <criterio resumido> | Parcial | Falha | <o que faltou> |
| <codigo> | C3 — <criterio resumido> | Nao encontrado | Nao testado | <motivo> |

## Detalhe por criterio

### <codigo> — C1: <criterio na integra>

- **Codigo:** <Atendido | Parcial | Nao encontrado> — `<arquivo>:<linha>` (commit `<hash>`): <o que implementa>
- **Operacao:** <Sucesso | Falha | Nao testado>
  - Pre-condicao: <...>
  - Passos: 1. <...> 2. <...>
  - Esperado: <...>
  - Obtido: <...>
  - Evidencia: `prints/01 - <criterio>.png`

## Fora do escopo e riscos

- <mudanca no codigo que nenhum criterio pede, ou risco observado>

## Pendencias para o dev

- <criterio> — <o que corrigir>
