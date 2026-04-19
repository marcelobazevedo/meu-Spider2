SELECT MAX(value) AS maior_valor_producao
FROM public.measure
JOIN public.lote ON measure.lote_id = lote.id
JOIN public.farm ON measure.farm_id = farm.id
JOIN public.kpi ON measure.id_kpi_mea = kpi.id
WHERE lote.name = 'C' AND farm.name = 'Parousia' AND kpi.name_kpi IN ('Producao', 'pro');
