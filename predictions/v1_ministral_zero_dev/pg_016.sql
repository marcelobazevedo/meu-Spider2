SELECT l.name AS nome_do_lote, m.date_record AS data_de_registro, m.value AS valor_proteina
FROM public.lote l
JOIN public.measure m ON l.id = m.lote_id
JOIN public.farm f ON m.farm_id = f.id
JOIN public.kpi k ON m.id_kpi_mea = k.id
WHERE l.name = 'C' AND f.name = 'Parousia' AND k.name_kpi = 'pro'
ORDER BY m.date_record DESC
LIMIT 1;
