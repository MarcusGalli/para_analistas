import { atom, read, update } from 'claude-code'
import type { Engine, Register } from 'claude-code'

import type { Os, Painel } from '../types'

// Painel das Ordens de Servico: le o Registro de `Ordens de Serviço/REGISTRO.md` e as
// pendencias de cada ficha OS.md; cada botao manda ao chat o pedido que aciona a skill certa.

const PANE = 'painel-os'
const painel = atom({ plugin: 'painel-os', key: 'painel' } as const, { lista: [], pendencias: {} }, {
  shape: 'painel-1',
})
const aberta = atom({ plugin: 'painel-os', key: 'aberta' } as const, '')

const BASES = ['Ordens de Serviço', '.', '..', '../Ordens de Serviço', 'para_analistas/Ordens de Serviço']
const TRILHA = [
  ['planejamento', 'Planejamento'],
  ['preparacao tecnica', 'Preparação Técnica'],
  ['execucao', 'Execução'],
  ['homologacao', 'Homologação'],
  ['conclusao', 'Conclusão'],
  ['concluida', 'Concluída'],
] as const

const semAcento = (s: string) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().trim()
const limpa = (s: string) => s.replace(/\*\*/g, '').replace(/`/g, '')

// Uma acao: `envia` manda o pedido direto; sem ele, o texto vai para a caixa do prompt para completar.
type Acao = { rotulo: string; texto: string; envia?: true }

function acoes(os: Os): Acao[] {
  const n = os.numero
  const hu: Acao = { rotulo: 'Gerar HU', texto: `Gere as HUs da OS ${n} que estão como "a criar" na rastreabilidade.`, envia: true }
  const prototipo: Acao = { rotulo: 'Protótipo', texto: `Faça o protótipo (skill mockup-telas) da OS ${n} para a tela: ` }
  const ef: Acao = { rotulo: 'Gerar EF', texto: `Gere ou atualize as Especificações Funcionais (EF, uma por demanda) da OS ${n}.`, envia: true }
  const comuns: Acao[] = [
    { rotulo: 'Situação e próximo passo', texto: `Como está a OS ${n}? Qual o próximo passo?`, envia: true },
    { rotulo: 'Triagem do que chegou', texto: `Faça a triagem do que chegou para a OS ${n} (caixa de entrada e Gmail).`, envia: true },
  ]
  const porFase: Record<string, Acao[]> = {
    planejada: [{ rotulo: 'Iniciar esta OS', texto: `Vamos iniciar a OS planejada ${n} (${os.titulo}).`, envia: true }],
    planejamento: [
      { rotulo: 'Consolidar demandas', texto: `Consolide as demandas da OS ${n} a partir das solicitações e documentos da pasta.`, envia: true },
      { rotulo: 'Registrar no OSMIO', texto: `Registre no OSMIO a solicitação, a OS e as demandas da OS ${n} (confira antes o que já está lá).`, envia: true },
      { rotulo: 'Informar número definitivo', texto: `O número definitivo da OS ${n} é ` },
      { rotulo: 'E-mail E2 (escopo)', texto: `Prepare o rascunho do E2 (aprovação de escopo) da OS ${n}.`, envia: true },
      { rotulo: 'Informar aprovação do escopo (R3)', texto: `Chegou a aprovação do escopo (R3) da OS ${n}: ` },
    ],
    'preparacao tecnica': [
      { rotulo: 'Criar tarefas de homologação', texto: `Crie no Redmine as tarefas de homologação da OS ${n}, uma por demanda (Paralisado, atribuídas a mim).`, envia: true },
      ef,
      prototipo,
      hu,
      { rotulo: 'Informar orçamento aprovado (R4)', texto: `Chegou a aprovação do orçamento (R4) da OS ${n}: ` },
    ],
    execucao: [
      ef,
      prototipo,
      { rotulo: 'Gerar/atualizar HU', texto: `Gere ou atualize as HUs da OS ${n} conforme o que foi desenvolvido.`, envia: true },
      { rotulo: 'Modelo de Dados', texto: `Gere o Modelo de Dados da OS ${n} (tabelas novas e alteradas).`, envia: true },
      { rotulo: 'Entregar no SVN', texto: `Prepare a entrega dos artefatos da OS ${n} no SVN (mostre a lista para eu confirmar).`, envia: true },
      { rotulo: 'Tarefas operacionais (homologação)', texto: `Abra no Redmine as tarefas operacionais de homologação da OS ${n} (configmap/secret, scripts, deploy).`, envia: true },
      { rotulo: 'E-mail E5 (entrega)', texto: `Prepare o rascunho do E5 (entrega para homologação) da OS ${n}.`, envia: true },
    ],
    homologacao: [
      { rotulo: 'Informar homologação aprovada (R6)', texto: `Chegou a aprovação da homologação (R6) da OS ${n}: ` },
      { rotulo: 'Acompanhar homologação', texto: `Como está a homologação da OS ${n} no Redmine? Confira os avisos no Gmail.`, envia: true },
      { rotulo: 'Registrar reunião', texto: `Reunião de homologação da OS ${n}: ` },
      { rotulo: 'Tarefas de produção', texto: `Tudo homologado na OS ${n}: abra no Redmine as tarefas operacionais de produção (merge na master, configmap/secret, scripts).`, envia: true },
    ],
    conclusao: [
      { rotulo: 'Acompanhar produção', texto: `Como estão as tarefas operacionais de produção da OS ${n} no Redmine?`, envia: true },
    ],
  }
  return [...(porFase[os.fase] ?? []), ...comuns]
}

function lerRegistro(texto: string): Os[] {
  const ini = texto.indexOf('## Registro de OS')
  if (ini < 0) return []
  const linhas = texto.slice(ini).split('\n').filter(l => l.trim().startsWith('|')).slice(2)
  return linhas.map(l => {
    const c = l.split('|').slice(1, -1).map(s => s.trim())
    const status = limpa(c[4] ?? '')
    const [fase, ...resto] = status.split(/\s*›\s*|\s+—\s+/)
    const pasta = (c[5] ?? '').match(/\]\(([^)]+)\)/)?.[1]
    return {
      numero: limpa(c[0] ?? ''),
      titulo: limpa(c[2] ?? ''),
      sigla: limpa(c[3] ?? ''),
      fase: semAcento(fase ?? ''),
      marco: resto.join(' › '),
      pasta,
    }
  })
}

function lerPendencias(ficha: string): string[] {
  const ini = ficha.search(/^## Pend/m)
  if (ini < 0) return []
  const corpo = ficha.slice(ini).split('\n').slice(1)
  const fim = corpo.findIndex(l => l.startsWith('## '))
  return (fim < 0 ? corpo : corpo.slice(0, fim))
    .filter(l => l.startsWith('- [ ]'))
    .map(l => l.slice(5).trim())
}

async function carregar($: Engine) {
  let base: string | undefined
  for (const b of BASES) {
    if (await $.fs.exists(`${b}/Ordemdeservico.md`).catch(() => false)) {
      base = b
      break
    }
  }
  if (base === undefined) {
    await update($, painel, () => ({ lista: [], pendencias: {}, erro: 'Não achei Ordens de Serviço/Ordemdeservico.md a partir desta pasta.' }))
    return
  }
  const lista = lerRegistro(await $.fs.read(`${base}/REGISTRO.md`))
  const pendencias: Record<string, string[]> = {}
  for (const os of lista) {
    if (os.pasta === undefined) continue
    const ficha = await $.fs.read(`${base}/${os.pasta}`).catch(() => '')
    pendencias[os.numero] = lerPendencias(ficha)
  }
  // Com segundos: um clique em Atualizar sempre muda o que aparece.
  const atualizadoEm = new Date(await $.clock.now()).toLocaleTimeString('pt-BR')
  await update($, painel, () => ({ base, lista, pendencias, atualizadoEm }))
  await update($, aberta, atual =>
    lista.some(o => o.numero === atual) ? atual : (lista.find(o => o.pasta !== undefined)?.numero ?? ''),
  )
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'painel-os', description: 'Abre o painel das Ordens de Serviço' })
    void carregar($)
    void $.ui.open({ id: PANE, title: 'Ordens de Serviço' })
    return next(e)
  })

  on('command.run', { command: 'painel-os' }, async $ => {
    await carregar($)
    await $.ui.open({ id: PANE, title: 'Ordens de Serviço' })
    return { text: 'Painel das OS aberto.' }
  })

  // Depois de cada turno a ficha pode ter mudado: recarrega.
  on('turn.complete', async ($, e, next) => {
    const r = await next(e)
    void carregar($)
    return r
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button, Markdown } = $.ui.resolve(e)
    const p = await read($, painel)
    const sel = await read($, aberta)
    const pedir = (a: Acao) =>
      a.envia ? void $.prompt.submit({ text: a.texto, asUser: true }) : void $.prompt.fill({ text: a.texto })

    const trilha = (os: Os) => {
      const i = TRILHA.findIndex(([k]) => k === os.fase)
      if (i < 0) return <Text color="warning" bold>{os.fase.toUpperCase()}</Text>
      return (
        <Box flexDirection="row" flexWrap="wrap" columnGap="sm">
          {TRILHA.map(([k, nome], j) => (
            <Text key={k} color={j < i ? 'success' : j === i ? 'claude' : 'inactive'} bold={j === i}>
              {j < i ? '✓' : j === i ? '●' : '○'} {nome}{j < TRILHA.length - 1 ? ' →' : ''}
            </Text>
          ))}
        </Box>
      )
    }

    return (
      <Box flexDirection="column" gap="sm" padding="sm">
        <Box flexDirection="row" flexWrap="wrap" gap="sm">
          <Button key="nova" variant="primary" label="+ Nova OS" onPress={() => void $.prompt.fill({ text: '/nova-os ' })} />
          <Button key="todas" label="Situação de todas" onPress={() => void $.prompt.submit({ text: 'Monte o painel de situação de todas as OS do Registro.', asUser: true })} />
          <Button key="atualizar" label="Atualizar" onPress={() => void carregar($)} />
          {p.atualizadoEm !== undefined && <Text dimColor>Atualizado às {p.atualizadoEm}</Text>}
        </Box>
        {p.erro !== undefined && <Text color="error">{p.erro}</Text>}
        {p.lista.length === 0 && p.erro === undefined && <Text dimColor>Nenhuma OS no Registro.</Text>}
        {p.lista.map(os => {
          const isAberta = os.numero === sel
          const pend = p.pendencias[os.numero] ?? []
          return (
            <Box key={os.numero} flexDirection="column" gap="xs" padding="sm" borderStyle="round" borderColor={isAberta ? 'claude' : 'subtle'}>
              <Button key={`os-${os.numero}`} plain onPress={() => void update($, aberta, () => (isAberta ? '' : os.numero))}>
                <Text bold>{os.numero}</Text> <Text dimColor>{os.sigla}</Text> <Text>{os.titulo}</Text>
              </Button>
              {trilha(os)}
              {os.marco !== '' && <Text dimColor>{os.marco}</Text>}
              {isAberta && pend.length > 0 && (
                <Box flexDirection="column">
                  <Text bold>Pendências ({pend.length})</Text>
                  <Markdown text={pend.map(t => `- ${t}`).join('\n')} />
                </Box>
              )}
              {isAberta && (
                <Box flexDirection="column" gap="xs">
                  <Text bold>O que fazer agora</Text>
                  <Box flexDirection="row" flexWrap="wrap" gap="xs">
                    {acoes(os).map(a => (
                      <Button key={`${os.numero}-${a.rotulo}`} variant={a.envia ? 'secondary' : undefined} label={a.envia ? a.rotulo : `${a.rotulo}…`} onPress={() => pedir(a)} />
                    ))}
                  </Box>
                  <Text dimColor size="caption">Botão com … abre o texto na caixa do chat para você completar.</Text>
                </Box>
              )}
            </Box>
          )
        })}
      </Box>
    )
  })
}
