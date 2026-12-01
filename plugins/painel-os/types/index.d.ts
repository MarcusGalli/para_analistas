export type Os = {
  numero: string
  titulo: string
  sigla: string
  fase: string
  marco: string
  pasta?: string
}

export type Painel = {
  base?: string
  lista: Os[]
  pendencias: Record<string, string[]>
  erro?: string
  atualizadoEm?: string
}

declare module 'claude-code' {
  interface PluginState {
    'painel-os': { painel: Shaped<Painel>; aberta: string }
  }
}
