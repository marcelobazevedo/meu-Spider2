WITH indicator_ranges AS (
  SELECT
    k.name_kpi AS indicador,
    MAX(m.value) - MIN(m.value) AS amplitude
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  GROUP BY k.name_kpi
)
SELECT
  indicador,
  amplitude
FROM indicator_ranges
ORDER BY amplitude DESC
LIMIT 1;