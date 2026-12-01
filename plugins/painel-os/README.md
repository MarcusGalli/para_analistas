# painel-os

Painel ao lado do chat com as Ordens de Servico do Registro (`Ordens de Serviço/REGISTRO.md`):
numero, superintendencia, fase na trilha Orcando → Aberta → Execucao → Homologacao → Concluida, marco
atual, pendencias abertas da ficha `OS.md` e botoes com as acoes de cada fase (consolidar demandas, E2,
OSMIO, HU, EF (Especificação Funcional), tarefas do Redmine, E5...). Botao sem reticencias manda o pedido ao chat; com "…" so preenche
a caixa do prompt para completar. Recarrega ao fim de cada turno; `/painel-os` reabre.

Instalacao (na raiz do repositorio):

    claude plugin marketplace add ./ --scope local
    claude plugin install painel-os@analistas --scope local

Testes: `claude plugin test plugins/painel-os`.
