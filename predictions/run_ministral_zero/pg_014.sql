SELECT lote.name AS "nome do lote", measure.date_record AS "data de registro", measure.value AS "valor mais recente de Feed Cost"
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
JOIN public.farm ON measure.farm_id = farm.id
WHERE kpi.name_kpi = 'Feed Cost'
AND farm.name = 'Parousia'
AND lote.type = 'B'
ORDER BY measure.date_record DESC
LIMIT 1;
