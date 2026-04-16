SELECT lote_id AS lote
FROM public.measure m1
JOIN public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi = 'Feed Cost'
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id AND m1.date_record = m2.date_record
JOIN public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'Producao'
GROUP BY lote_id
HAVING COUNT(m1.id) > 0 AND COUNT(m2.id) > 0
ORDER BY AVG(m1.value / m2.value) ASC
LIMIT 1;
