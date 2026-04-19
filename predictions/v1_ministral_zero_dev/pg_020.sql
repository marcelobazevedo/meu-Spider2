SELECT l.name AS nome_do_lote, m.date_record AS data_de_registro, m.value AS valor_mais_recente_de_media_de_producao
FROM public.lote l
JOIN public.measure m ON l.id = m.lote_id
JOIN public.kpi k ON m.id_kpi_mea = k.id
JOIN public.farm f ON m.farm_id = f.id
WHERE l.name = 'Lote N' AND f.name = 'Parousia' AND k.name_kpi IN ('Producao', 'pro')
ORDER BY m.date_record DESC
LIMIT 1;
