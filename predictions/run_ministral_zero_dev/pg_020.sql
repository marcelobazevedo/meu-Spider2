SELECT lote.name AS "nome do lote", measure.date_record AS "data de registro", measure.value AS "valor mais recente de média de produção"
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.farm ON measure.farm_id = farm.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE farm.name = 'Parousia'
AND lote.name = 'N'
AND kpi.name_kpi IN ('Producao', 'pro')
ORDER BY measure.date_record DESC
LIMIT 1;
