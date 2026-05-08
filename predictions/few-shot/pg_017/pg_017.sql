SELECT
  k.name_kpi AS indicador,
  AVG(m.value) AS valor_medio
FROM public.measure m
JOIN public.kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
HAVING AVG(m.value) > 100
ORDER BY valor_medio DESC;