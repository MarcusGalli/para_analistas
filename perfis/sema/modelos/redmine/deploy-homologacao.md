<!-- Tarefa operacional: Deploy em HOMOLOGACAO (fim da Execucao, antes do E5).
     Tipo: Tarefa operacional, no mesmo projeto da OS; relacionada a OS ("relacionado a"), nunca subtarefa.
     Atribuido para: o analista. Depois de avaliar, o analista atribui a CTI.
     Projetos, versoes e MRs: informados pelo dev (os mesmos do campo PROJETOS do script de versionamento).
     Links do MR: URL pura, sem [[ ]] (no Redmine vira link de wiki).
     A descricao pode ter uma orientacao, lembrete ou instrucao especifica, mas SEMPRE traz, para cada
     projeto: nome, versao e link do MR (para a CTI clicar e aprovar/analisar). -->

Assunto: Promoção da versão para HOMOLOGACAO – SIGA Versão OS [NNN-AAAA] - [MÓDULO] - [SIGLA]

Solicitamos a implantação em [AMBIENTE] da versão que compõe os serviços relacionados à Ordem de Serviço nº [NNN/AAAA], conforme relacionado abaixo.

[PROJETO] [VERSÃO DO PROJETO]
MR #[NÚMERO DO MR]
[LINK DO MR]

[PROJETO] [VERSÃO DO PROJETO]
MR #[NÚMERO DO MR]
[LINK DO MR]

Critérios de aceite

* Versão implantada corretamente no ambiente de [AMBIENTE].
* Serviços inicializados sem erros.
* Disponibilidade do sistema para realização dos testes funcionais.

Em caso de erro durante a execução, interromper a atividade e entrar em contato com o solicitante.

<!-- Exemplo do bloco de projetos:
agendamento-server 1.4.0
MR #27
http://gitlab-sema-system.apps.ocp.sema.mt.gov.br/negocio/agendamento/agendamento-server/-/merge_requests/27

licenciamento-server 1.26.0
MR #1326
http://gitlab-sema-system.apps.ocp.sema.mt.gov.br/negocio/licenciamento/licenciamento-server/-/merge_requests/1326
-->
