SELECT lote.id
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi IN ('Producao', 'pro')
JOIN public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'preco_leite'
JOIN public.lote lote ON m1.lote_id = lote.id
JOIN public.farm farm ON m1.farm_id = farm.id AND farm.name = 'Parousia'
WHERE m1.date_record = m2.date_record
GROUP BY lote.id
HAVING SUM(m1.value * m2.value) / COUNT(m1.date_record) =
    (SELECT MAX(SUM(m1.value * m2.value) / COUNT(m1.date_record))
     FROM public.measure m1
     JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
     JOIN public.kpi k1 ON m1.id_kpi_mea = k1.id AND k1.name_kpi IN ('Producao', 'pro')
     JOIN public.kpi k2 ON m2.id_kpi_mea = k2.id AND k2.name_kpi = 'preco_leite'
     JOIN public.farm farm ON m1.farm_id = farm.id AND farm.name = 'Parousia'
     WHERE m1.date_record = m2.date_record
     GROUP BY m1.lote_id);
