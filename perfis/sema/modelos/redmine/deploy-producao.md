<!-- Tarefa operacional: Deploy em PRODUCAO (Conclusao, so depois de tudo homologado).
     Igual ao Deploy em homologacao, exceto: numero da versao (x.y.z) no assunto e na descricao, e o
     terceiro criterio de aceite (acompanhamento e suporte, em vez de testes funcionais).
     Tipo: Tarefa operacional, no mesmo projeto da OS; relacionada a OS ("relacionado a"), nunca subtarefa.
     Atribuido para: o analista. Depois de avaliar, o analista atribui a CTI.
     Numero da versao: vem da Tarefa de Versionamento (o mesmo do script de versionamento de producao).
     Projetos, versoes e MRs (MR na master): informados pelo dev; os mesmos do campo PROJETOS do script.
     Links do MR: URL pura, sem [[ ]]. Sempre nome, versao e link do MR de cada projeto. -->

Assunto: Promoção da versão para PRODUÇÃO – SIGA Versão [X.Y.Z] OS [NNN-AAAA] - [MÓDULO] - [SIGLA]

Solicitamos a implantação em [AMBIENTE] da versão [X.Y.Z] que compõe os serviços relacionados à Ordem de Serviço nº [NNN/AAAA], conforme relacionado abaixo.

[PROJETO] [VERSÃO DO PROJETO]
MR #[NÚMERO DO MR]
[LINK DO MR]

[PROJETO] [VERSÃO DO PROJETO]
MR #[NÚMERO DO MR]
[LINK DO MR]

Critérios de aceite

* Versão implantada corretamente no ambiente de [AMBIENTE].
* Serviços inicializados sem erros.
* Disponibilidade do sistema para acompanhamento e suporte.

Em caso de erro durante a execução, interromper a atividade e entrar em contato com o solicitante.
