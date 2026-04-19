SELECT l.id AS lote_id,
       AVG(CASE WHEN k1.name_kpi = 'Producao' THEN m1.value ELSE NULL END) /
       AVG(CASE WHEN k2.name_kpi = 'Consumo' THEN m2.value ELSE NULL END) AS ratio_prod_consumo
FROM public.lote l
JOIN public.farm f ON f.id = l.farm_id
JOIN public.measure m1 ON m1.lote_id = l.id AND m1.farm_id = f.id
JOIN public.measure m2 ON m2.lote_id = l.id AND m2.farm_id = f.id
JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea AND k1.name_kpi = 'Producao'
JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea AND k2.name_kpi = 'Consumo'
WHERE f.name = 'Parousia'
GROUP BY l.id
HAVING COUNT(DISTINCT m1.date_record) > 0
   AND COUNT(DISTINCT m2.date_record) > 0
   AND COUNT(DISTINCT m1.date_record) = COUNT(DISTINCT m2.date_record)
ORDER BY ratio_prod_consumo DESC
LIMIT 1;
