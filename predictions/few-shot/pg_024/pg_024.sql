WITH indicator_ranges AS (
  SELECT
    k.name_kpi AS indicador,
    MAX(m.value) - MIN(m.value) AS amplitude
  FROM public.measure m
  JOIN public.kpi k ON k.id = m.id_kpi_mea
  JOIN public.farm f ON f.id = m.farm_id
  WHERE f.name = 'Parousia'
  GROUP BY k.name_kpi
)
SELECT
  indicador
FROM indicator_ranges
ORDER BY amplitude ASC
LIMIT 1;