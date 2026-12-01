# Repositorios SVN disponiveis

> Mantido pelo Claude. Uma ficha por working copy em `.SVN/`. Copie o modelo abaixo.

<!-- MODELO
### <nome-da-pasta>
- **Pasta:** `.SVN/<nome-da-pasta>`
- **URL:** <url svn>
- **Projetos relacionados:** <nomes de PROJETOS.md>
- **Onde salvar cada tipo de documento:**
  - Relatorios: `<subpasta>`
  - Especificacoes / design / planos: `<subpasta>`
  - Scripts SQL: `<subpasta>`
  - Documentos para o cliente (.docx/.pdf): `<subpasta>`
- **Padrao de nome:** <se o cliente exigir algo alem de AAAA-MM-DD-tema>
- **Padrao de mensagem de commit:** <ex.: "[OS 1234] descricao">
- **Observacoes:** <regras do cliente, pastas que nao devem ser tocadas>
- **Atualizado em:** AAAA-MM-DD
-->

### SIGA
- **Pasta:** `.SVN/SIGA` (~5.400 arquivos, 1,4 GB; leitura sem login)
- **URL:** `http://andira.sema.mt.gov.br/svn/SIGA/`
- **Projetos relacionados:** todos os do SIGA em PROJETOS.md
- **Pasta por modulo/superintendencia:** `0-SIGA_STI` (uso comum/STI), `1-Modulo_GestaoFlorestal_SUGF`,
  `2-Modulo_Recursos Hidricos_SURH`, `3-Modulo_LicenciamentoAmbienta_SUIMIS`, `4..6-Modulo_CAR_*`,
  `7-Modulo_Arrecadacao`, `8-Modulo_Autuacao`, `9-Modulo_Responsabilizacao`,
  `10-Modulo_Inventario_Florestal`, `11-Arquitetura_SIGA`, `12-Modulo_LAC`;
  referencia: `Documento_Referencia_Futura_DRF_SIGA/<SUGF|SUIMIS|SURH|Inrtegrador_SINAFLOR>`,
  `Modelo_de_Dados_do_SIGA`.
- **Dentro do modulo, uma pasta por entrega:** `OS_<nnn>-<aaaa>` (padrao atual) ou
  `<versao-siga>` (ex.: `2.64.0`, nos modulos mais antigos). Copie de `MODELO PASTA numero_da_versao_siga`
  ou de uma OS recente.
- **Onde salvar cada tipo de documento (dentro da pasta da OS):**
  - Prototipos: `01-Negocio/01-Prototipo`
  - Historias de usuario: `01-Negocio/02-HistoriaUsuario`
  - Correcoes e FIX: `01-Negocio/03-Correções e FIX`
  - Geo: `02-Geo`
  - Modelo de dados: `03-BancoDados/01 - ModeloDados`; scripts SQL: `03-BancoDados/02 - ScriptSQL`
  - Documento de integracao/API: `04-DocumentoIntegracaoAPI`
  - Atas, e-mails, relatorios tecnicos/executivos (design), SOA, testes:
    `05-DocumentosDiversos/{01-AtasReuniao, 02-Emails, 03-Design, 04-Soa, 05-Teste}`
  - Fiscalizacao: `06-Fiscalizacao`
  - A numeracao das subpastas varia entre OS (algumas tem `02-Arquitetura`, `05-Integração`): siga a da OS.
- **Padrao de nome (cliente):** pasta sem conteudo leva `Não se aplica.txt`. Scripts SQL:
  `NN-DESCRICAO-OS<nnn>.sql` (ex.: `01-VERSAO-2-70-0-OS125.sql`). Relatorios: `OS<nnn> Relatório
  Técnico — <tema> (OS <nnn>-<aaaa>).pdf`. Modelos `.docx` ficam na propria pasta (`MODELO ...`).
- **Padrao de mensagem de commit (definido pelo analista):**
  `Entrega dos artefatos da Ordem de Serviço nº <nnn>/<aaaa>` (+ o que foi entregue, se ajudar).
- **Observacoes:** nomes de pasta com acento e espaco (cuidado em comandos).
- **Atualizado em:** AAAA-MM-DD (modelo do perfil SEMA)
