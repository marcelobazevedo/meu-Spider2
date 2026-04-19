SELECT l.name AS nome_do_lote, m.date_record AS data_de_registro, m.value AS valor_consumo
FROM public.lote l
JOIN public.measure m ON l.id = m.lote_id
JOIN public.farm f ON m.farm_id = f.id
WHERE l.name = 'Lote B' AND f.name = 'Parousia'
AND m.id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'Consumo')
ORDER BY m.date_record DESC
LIMIT 1;
