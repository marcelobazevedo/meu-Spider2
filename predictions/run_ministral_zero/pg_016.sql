SELECT lote.name AS nome_do_lote, measure.date_record AS data_de_registro, MAX(measure.value) AS valor_proteina
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.farm ON measure.farm_id = farm.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE farm.name = 'Parousia' AND lote.name = 'C' AND kpi.name_kpi = 'pro'
GROUP BY lote.name, measure.date_record, measure.farm_id
ORDER BY measure.date_record DESC
LIMIT 1;
