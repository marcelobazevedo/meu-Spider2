WITH RankedRecords AS (
  SELECT
    k.name_kpi AS indicador,
    m.date_record AS data_registro,
    l.name AS lote,
    m.value AS valor,
    ROW_NUMBER() OVER (PARTITION BY k.name_kpi ORDER BY m.date_record DESC) as rn
  FROM measure m
  JOIN kpi k ON k.id = m.id_kpi_mea
  JOIN lote l ON l.id = m.lote_id
)
SELECT
  indicador,
  data_registro,
  lote,
  valor
FROM RankedRecords
WHERE rn = 1
ORDER BY indicador;