import { expect, test } from 'claude-code/testing'

const REGISTRO = `# OS
## Registro de OS

| Numero | Numero anterior | Titulo | Superintendencia | Status › marco | Pasta |
|---|---|---|---|---|---|
| 155/2026 | T001/2026 | Multiplos CAR | SUIMIS | Planejamento › aguardando E2 | [155-2026](155-2026/OS.md) |
| T002/2026 | — | Multiplas demandas | SUIMIS | Planejada — nao iniciada | — |
`
const FICHA = `# OS 155
## Pendencias

- [x] feito
- [ ] Enviar o **E2**
## Documentos
`

const PANE = {
  plugin: 'painel-os',
  component: 'Pane',
  requestId: 'painel-os',
  props: { title: 'OS', isFocused: false, bodyColumns: 60, placement: 'dock', scroll: { offset: 0, bodyRows: 40 }, view: {} },
} as const

test('lista as OS, abre a primeira e manda a acao ao chat', async ($, on) => {
  const enviados: string[] = []
  on('command.register', () => ({ value: { command: 'painel-os' } }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('clock.now', () => ({ value: Date.UTC(2026, 10, 5, 15, 30, 45) }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('fs.exists', (_, e) => ({ value: e.path.split('\\').join('/').endsWith('painel-os/Ordens de Serviço/Ordemdeservico.md') }))
  on('fs.read', (_, e) => ({ value: e.path.endsWith('OS.md') ? FICHA : REGISTRO }))
  on('prompt.submit', (_, e) => {
    enviados.push(e.text)
    return { text: e.text }
  })

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  await $.command.run({ command: 'painel-os', args: '' })
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })

  expect((await ui.find({ type: 'Text', text: /Atualizado às/ }))?.text).toMatch(/^Atualizado às \d{2}:\d{2}:\d{2}$/)
  expect((await ui.find({ type: 'Text', text: /aguardando E2/ }))?.text).toBe('aguardando E2')
  expect((await ui.find({ type: 'Text', text: /PLANEJADA/ }))?.text).toBe('PLANEJADA')
  expect((await ui.find({ type: 'Text', text: /Pendências/ }))?.text).toBe('Pendências (1)')
  await ui.press({ key: '155/2026-E-mail E2 (escopo)' })
  expect(enviados).toEqual(['Prepare o rascunho do E2 (aprovação de escopo) da OS 155/2026.'])
  await ui.unmount()
})
