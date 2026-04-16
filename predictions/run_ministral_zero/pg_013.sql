SELECT l.name AS nome_do_lote, m.date_record AS data_de_registro, m.value AS valor_consumo
FROM public.measure m
JOIN public.lote l ON m.lote_id = l.id
JOIN public.farm f ON m.farm_id = f.id
JOIN public.kpi k ON m.id_kpi_mea = k.id
WHERE f.name = 'Parousia' AND l.name = 'Lote B'
AND k.name_kpi = 'Consumo'
ORDER BY m.date_record DESC
LIMIT 1;
