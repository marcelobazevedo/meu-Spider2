SELECT lote.name AS nome_do_lote, MAX(measure.date_record) AS data_de_registro, MAX(measure.value) AS valor_mais_recente_de_gordura
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.farm ON measure.farm_id = farm.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE farm.name = 'Parousia' AND lote.name = 'C' AND kpi.name_kpi = 'fat'
GROUP BY lote.name, measure.lote_id, measure.farm_id, measure.id_kpi_mea, farm.name, lote.id, kpi.id
ORDER BY data_de_registro DESC
LIMIT 1;
