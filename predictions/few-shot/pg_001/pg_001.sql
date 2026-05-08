WITH max_values AS (
  SELECT
    k.name_kpi AS indicador,
    MAX(m.value) AS max_valor
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  GROUP BY k.name_kpi

  UNION ALL

  SELECT
    d.atributo AS indicador,
    MAX(d.value) AS max_valor
  FROM public.dado_complementar d
  GROUP BY d.atributo
)
SELECT
  indicador
FROM max_values
ORDER BY max_valor DESC
LIMIT 1;