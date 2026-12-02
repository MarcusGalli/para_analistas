# Pedidos de melhoria para o OSMIO

Levantados no uso real do OSMIO numa OS real, em 26/10/2026.
Organizados por viabilidade: primeiro o que é rápido e tira atrito do dia a dia; depois o que
exige mais desenvolvimento, mas destrava a automação do fluxo da OS.

## Onda 1 — Rápidos (baixo esforço, alto ganho)

| # | Pedido | Problema hoje | Ganho |
|---|---|---|---|
| 1 | **Anexos na OS** (e na demanda), reaproveitando o componente "Anexos" que já existe na Solicitação | A OS não tem onde guardar ofício, e-mail de aprovação de escopo (R3), aprovação do orçamento (R4), atas | Evidências dos portões ficam na própria OS |
| 2 | **Status "Em OS" automático** na solicitação ao vincular a primeira demanda | Hoje a troca de Aberta para Em OS é manual e fácil de esquecer | Backlog sempre coerente |
| 3 | **Data de Início opcional** enquanto a OS está em "Orçando" | O OSMIO não salva a OS sem data de início, que ainda não existe nessa fase | Data real, sem valor "inventado" |
| 4 | **Busca por texto na lista de OS** (como já existe em Solicitações) | Para achar uma OS é preciso filtrar e paginar | Menos tempo procurando |
| 5 | **Limpeza de cadastros**: remover o solicitante "asdasdasd" e a OS "TESTE-DESCARTAVEL-2026-10-09" | Opções erradas induzem a classificação errada | Cadastros confiáveis |
| 6 | **Campos na OS**: Redmine da OS (número e link), Sprint, pasta do SVN | Essas referências ficam só no título ou fora do OSMIO | Rastreabilidade OSMIO ↔ Redmine ↔ SVN |
| 7 | **Datas de aprovação na OS**: escopo aprovado em / orçamento aprovado em (com o e-mail anexado) | Não há registro de quando cada portão foi cumprido | Controle do prazo e evidência do portão |
| 8 | **Campo "Item da planilha"** na solicitação (número do item de backlog do setor) | O número vai no início do título, por convenção | Busca e conferência com a planilha do setor |
| 18 | **Campo "Prefixo" no cadastro de Sistemas** (uma ou duas letras), aplicado ao número da solicitação | O OSMIO não tem esse campo: o prefixo é digitado no título, conforme uma lista mantida fora do sistema | Numeração padronizada por setor/projeto, sem depender de memória |

## Onda 2 — Médios

| # | Pedido | Problema hoje | Ganho |
|---|---|---|---|
| 9 | **Número definitivo separado do título da OS**, com histórico do número temporário | O número fica dentro do título ("OS###/2026 …", "OS155/2026 …") | Troca do temporário pelo definitivo sem reescrever o título |
| 10 | **Status "Planejamento" antes de "Orçando"** | "Orçando" mistura levantamento de escopo e orçamento | Painel mostra o que está travado e onde |
| 11 | **Marco interno da OS** (ex.: aguardando aprovação do escopo, aguardando Redmine da SEMA, com o financeiro) | O status não diz por que a OS está parada | Acompanhamento sem abrir cada OS |
| 12 | **Critério de aceite e Memória de cálculo como campos próprios** da demanda (hoje tudo vai na Descrição) | Ao copiar para o Redmine é preciso recortar o texto à mão | Exportação limpa para o Redmine |
| 13 | **Exportar as demandas no formato da Tarefa de Homologação do Redmine** (título, descrição, critério de aceite) | Cópia manual, demanda por demanda | Menos retrabalho e menos divergência |
| 14 | **Sugestão de itens de serviço por IA como opção, com referência da estimativa de esforço** | Na OS 155 a IA sugeriu 35,22 UST para demandas estimadas em 150 h pela equipe | Evita valores muito fora da estimativa |

## Onda 3 — Estruturantes (maior esforço, destravam a automação)

| # | Pedido | Problema hoje | Ganho |
|---|---|---|---|
| 15 | **API REST com token por usuário**: ler e gravar solicitações, OS, demandas e vínculos | Toda operação é feita pela tela (ou por automação do navegador, frágil) | Ferramentas do analista cadastram e conferem direto, com segurança |
| 16 | **Importar a planilha Google do setor** e apontar itens novos, alterados e mudança de prioridade | O analista copia a planilha para o OSMIO à mão | Backlog sempre igual ao do cliente |
| 17 | **Aviso de solicitações parecidas** entre superintendências | Redundâncias dependem da memória do analista | Uma solução atende várias áreas |

## Sugestão de ordem

1. Onda 1 inteira (itens 1 a 8 e 18): poucos dias de trabalho, tira o atrito imediato.
2. Itens 15 (API) e 12/13 (campos da demanda + exportação Redmine): é o que mais acelera o fluxo da OS.
3. Demais itens da Onda 2 e a Onda 3.
