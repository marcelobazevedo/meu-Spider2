SELECT l.name AS nome_do_lote, m.date_record AS data_de_registro, m.value AS valor_mais_recente_de_sobras
FROM public.lote l
JOIN public.measure m ON l.id = m.lote_id
JOIN public.farm f ON m.farm_id = f.id
WHERE l.name = 'E' AND f.name = 'Parousia'
ORDER BY m.date_record DESC
LIMIT 1;
