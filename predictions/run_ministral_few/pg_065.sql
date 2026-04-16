SELECT m.value
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k.name_kpi = 'DEL'
  AND EXTRACT(MONTH FROM m.date_record) = 1
  AND EXTRACT(YEAR FROM m.date_record) = 2026
GROUP BY m.lote_id
HAVING AVG(m.value) = (SELECT AVG(m2.value)
                       FROM public.measure m2
                       JOIN public.farm f2 ON f2.id = m2.farm_id
                       JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
                       WHERE f2.name = 'Parousia'
                         AND k2.name_kpi = 'DEL'
                         AND EXTRACT(MONTH FROM m2.date_record) = 1
                         AND EXTRACT(YEAR FROM m2.date_record) = 2026)
LIMIT 1;
