SELECT
    AVG(m1.value) FILTER (WHERE m1.date_record >= DATE '2026-01-01' AND m1.date_record < DATE '2026-02-01') AS media_janeiro,
    AVG(m2.value) FILTER (WHERE m2.date_record >= DATE '2026-02-01' AND m2.date_record < DATE '2026-03-01') AS media_fevereiro,
    ABS(AVG(m2.value) - AVG(m1.value)) AS variacao_absoluta_media_producao
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi IN ('Producao', 'pro')
JOIN public.lote l ON l.id = m1.lote_id
WHERE l.name = 'Lote N'
GROUP BY l.id;
