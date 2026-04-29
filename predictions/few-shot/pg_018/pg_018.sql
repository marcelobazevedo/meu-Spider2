SELECT
  DATE_TRUNC('month', m.date_record) AS mes,
  SUM(m.value) AS soma_producao
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'Producao'
GROUP BY mes
ORDER BY mes;