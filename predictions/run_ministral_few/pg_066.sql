SELECT m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND EXTRACT(MONTH FROM m.date_record) = 2
  AND EXTRACT(YEAR FROM m.date_record) = 2026
ORDER BY m.date_record DESC
LIMIT 1;
