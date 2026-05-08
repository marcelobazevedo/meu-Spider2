WITH recent_records AS (
  SELECT
    l.id AS lote_id,
    l.name AS lote,
    m.date_record AS data,
    m.value AS valor,
    ROW_NUMBER() OVER (PARTITION BY l.id ORDER BY m.date_record DESC) as rn
  FROM measure m
  JOIN lote l ON l.id = m.lote_id
  JOIN farm f ON f.id = m.farm_id
  JOIN kpi k ON k.id = m.id_kpi_mea
  WHERE f.name = 'Parousia'
  AND k.name_kpi = 'preco_leite'
)
SELECT
  lote,
  data,
  valor
FROM recent_records
WHERE rn = 1
ORDER BY lote;