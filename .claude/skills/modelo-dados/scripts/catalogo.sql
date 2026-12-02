-- Catalogo das tabelas e views do schema do apelido (rodar uma vez por schema, com db.py --csv).
-- Uma linha por coluna, com tipo do objeto, PK/FK, comentarios e destino das FKs (inclusive em outro schema).
-- Parametro :tabelas = lista separada por virgula, ou * para o schema inteiro (tabelas e views).
WITH alvo AS (
  SELECT table_name, 'TABELA' AS obj_type FROM user_tables
   WHERE :tabelas = '*' OR INSTR(',' || :tabelas || ',', ',' || table_name || ',') > 0
  UNION ALL
  SELECT view_name, 'VIEW' FROM user_views
   WHERE :tabelas = '*' OR INSTR(',' || :tabelas || ',', ',' || view_name || ',') > 0
),
pk AS (
  SELECT kc.table_name, kc.column_name
    FROM user_constraints k JOIN user_cons_columns kc ON kc.constraint_name = k.constraint_name
   WHERE k.constraint_type = 'P'
),
fk AS (
  SELECT kc.table_name, kc.column_name, k.r_owner, k.r_constraint_name, kc.position
    FROM user_constraints k JOIN user_cons_columns kc ON kc.constraint_name = k.constraint_name
   WHERE k.constraint_type = 'R'
)
SELECT USER AS owner, c.table_name, a.obj_type, c.column_id, c.column_name, c.data_type, c.char_length,
       c.data_length, c.data_precision, c.data_scale, c.nullable,
       tc.comments AS tab_comment, cc.comments AS col_comment,
       CASE WHEN pk.column_name IS NOT NULL THEN 'S' END AS pk,
       CASE WHEN rc.column_name IS NOT NULL THEN rc.owner || '.' || rc.table_name || '.' || rc.column_name END AS fk
  FROM user_tab_columns c
  JOIN alvo a ON a.table_name = c.table_name
  LEFT JOIN user_tab_comments tc ON tc.table_name = c.table_name
  LEFT JOIN user_col_comments cc ON cc.table_name = c.table_name AND cc.column_name = c.column_name
  LEFT JOIN pk ON pk.table_name = c.table_name AND pk.column_name = c.column_name
  LEFT JOIN fk ON fk.table_name = c.table_name AND fk.column_name = c.column_name
  LEFT JOIN all_cons_columns rc ON rc.owner = fk.r_owner AND rc.constraint_name = fk.r_constraint_name
                               AND rc.position = fk.position
 ORDER BY c.table_name, c.column_id
