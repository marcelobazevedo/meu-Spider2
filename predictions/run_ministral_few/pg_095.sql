SELECT l.id AS lote_id, AVG(m1.value / m2.value) AS media_razao
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.farm f ON f.id = m1.farm_id
JOIN public.lote l ON l.id = m1.lote_id
JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea AND k1.name_kpi = 'Producao'
JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea AND k2.name_kpi = 'Consumo'
WHERE f.name = 'Parousia'
GROUP BY l.id
HAVING COUNT(DISTINCT m1.date_record) = COUNT(DISTINCT m2.date_record)
ORDER BY media_razao DESC
LIMIT 1;
