---
name: modelo-dados
description: Gera o Modelo de Dados de uma Ordem de Servico (OS) — um HTML navegavel e autocontido so com as tabelas tratadas pela OS (criadas, alteradas e, opcionalmente, consultadas ou do passivo a documentar), com DER parcial (inclusive tabelas de outros schemas), dicionario de dados, tabelas relacionadas e scripts — e o script de documentacao do banco (COMMENT ON), coerente com as HU. Use quando o analista pedir modelo de dados, dicionario de dados, DER, documentar tabelas/banco, COMMENT ON ou "Documentar_banco-de-dados".
---

# Modelo de Dados da OS (e documentacao do banco)

Entregavel da **Execucao**, obrigatorio quando a OS cria ou altera tabelas; tabelas so consultadas sao
opcionais. Gerado na pasta da OS e publicado no GitLab da empresa em `docs/OS-NNN-AAAA/BancoDados/`
(`ModeloDados/` para o HTML, `ScriptSQL/` para os scripts; ver `contexto/GITLAB.md`), por MR, para o dev
consultar. Vai ao SVN so na entrega (fim da Execucao, com o E5), pelo de-para. A versao REVISAO nao vai a nenhum dos dois.

- **Por OS, nao "geral":** so as tabelas da OS. O modelo geral (SchemaSpy por schema, em
  `Modelo_de_Dados_do_SIGA` no SVN) so e gerado quando o cliente pedir para consolidar, fora da OS.
- **Destino no SVN:** `03-BancoDados/01 - ModeloDados/` da pasta da OS (ver `contexto/SVN.md`), arquivo
  `OS<nnn> Modelo de Dados — <tema> (OS <nnn>-<aaaa>).html`. Sem nenhuma tabela a documentar: `Não se aplica.txt`
  com uma justificativa curta.
- **Formato:** um unico HTML (CSS e diagrama embutidos, sem ZIP), que tambem imprime em PDF. Secoes:
  1. Diagrama entidade-relacionamento; 2. Entidades e dicionario de dados (descricao da tabela e das
  colunas); 3. Tabelas relacionadas (so a descricao da tabela); 4. Scripts relacionados.
- **Sem informacao de mudanca:** o documento nao diz o que e novo, alterado nem a qual demanda pertence.
  A justificativa das alteracoes fica nas HU, no orcamento e na Memoria de Calculo. Assim o modelo pode ir
  mesmo quando o banco nao muda de forma significativa, so para documentar o passivo.
- **Nunca citar a EF** no documento, no script nem em nada que va ao cliente: ela e interna. Fale da HU. As
  descricoes do banco sao coerentes com a HU.
- **Scripts:** o caso minimo de toda versao e o script de versionamento; sempre ha script na secao 4.
- **Escala (testado com o SIGA2_LICENCIAMENTO inteiro: 191 tabelas, 5 views, 264 FKs, ~1 MB):**
  - ate 12 tabelas: diagrama geral com as colunas e entidades abertas;
  - 13 a 40: diagrama geral so com os nomes (rolagem horizontal) e, em cada tabela, o diagrama dos
    relacionamentos diretos;
  - acima de 40: sem diagrama geral (ilegivel); cada tabela tem o seu diagrama;
  - a partir de 13: indice por schema, busca (tabela, coluna, descricao), entidades recolhiveis e
    "Expandir/Recolher todas"; na impressao tudo abre. Views entram marcadas como "view".
  - Cada diagrama por tabela mostra ate 8 pais e 8 filhas ("+ N outras") e ate 14 colunas (chaves primeiro).

## Passos

1. **Tabelas:** leia os scripts SQL da OS (CREATE/ALTER TABLE) e a HU (e a EF, internamente). Monte a lista
   por schema: criadas e alteradas (obrigatorias), consultadas pela funcionalidade e tabelas do passivo que
   valha documentar (opcionais).
2. **Catalogo:** para cada schema, rode `scripts/catalogo.sql` com o apelido do banco (ver
   `contexto/BANCOS.md`; prefira o ambiente onde a versao ja esta instalada):
   `uv run ferramentas/db.py <apelido> -f .claude/skills/modelo-dados/scripts/catalogo.sql -p tabelas=T1,T2 --csv <scratchpad>/cat_<schema>.csv`.
   Para o schema inteiro (tabelas e views): `-p "tabelas=*" --max 10000`; na spec, `{"schema": X, "todas": true}`.
   Inclua as **tabelas vizinhas** (destino das FKs e das referencias logicas, mesmo em outro schema).
3. **Referencias logicas:** coluna `ID_<algo>` sem FK no banco (comum entre schemas): descubra o destino
   no codigo, na EF ou pelo nome, e confirme no catalogo do outro schema.
4. **Descricoes:** o comentario do banco vale primeiro. Sem comentario, escreva a descricao coerente com a
   HU (linguagem de negocio, uma frase, sem jargao). Ela vai para o script de documentacao.
5. **Spec:** copie `modelo-spec.json` para a pasta da OS (`02_Documentacao/modelo-dados-spec.json`) e
   preencha. Gere:
   `python -I -X utf8 .claude/skills/modelo-dados/scripts/gerar_modelo_dados.py <spec> <cat1.csv> [<cat2.csv>...] --saida <OS>/02_Documentacao/`
   Para o analista revisar as descricoes novas, gere tambem com `--revisao` (arquivo `... - REVISAO.html`,
   que marca as propostas). **A versao de revisao nunca vai ao SVN.**
6. **Confira** no navegador: DER (setas e tabelas vizinhas), dicionario, "a descrever" restantes.
7. Ficha: coluna/portao "Modelo de Dados" e historico. Commit e push conforme as regras do repositorio.

## Documentacao do banco (COMMENT ON)

- **Objetos novos (regra da Execucao):** todo CREATE TABLE e ALTER TABLE ADD/MODIFY da OS ja vem com
  `COMMENT ON TABLE` e `COMMENT ON COLUMN` no mesmo script, com schema proprietario explicito. Peca ao dev
  e confira antes da entrega.
- **Passivo (tabelas sem comentario):** o gerador cria `NN-DOCUMENTAR_BANCO-DE-DADOS-OS<nnn>.sql` com os
  comentarios coerentes com as HU (so os que estao vazios no banco), conferencia antes/depois e rollback comentado.
  Apenas comentarios: nao altera estrutura nem dados. Vai em `03-BancoDados/02 - ScriptSQL` e segue o
  caminho dos outros scripts (tarefa operacional de scripts). **Quem executa e o analista/TI do cliente**, nunca o
  Claude.
- Com os comentarios no banco, o documento da OS e o SchemaSpy geral passam a vir completos sozinhos.
