SELECT lote.name AS nome_do_lote, measure.date_record AS data_de_registro, measure.value AS valor_mais_recente_de_sobras
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.farm ON measure.farm_id = farm.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE lote.name = 'E' AND farm.name = 'Parousia'
AND kpi.name_kpi = 'Sobras'
ORDER BY measure.date_record DESC
LIMIT 1;
