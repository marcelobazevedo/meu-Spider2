SELECT l.name AS nome_do_lote, m.date_record AS data_de_registro, m.value AS valor_producao
FROM public.measure m
JOIN public.lote l ON m.lote_id = l.id
JOIN public.farm f ON m.farm_id = f.id
JOIN public.kpi k ON m.id_kpi_mea = k.id
WHERE l.name = 'Lote A' AND f.name = 'Parousia'
AND k.name_kpi IN ('Producao', 'pro')
ORDER BY m.date_record DESC
LIMIT 1;
