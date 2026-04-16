SELECT COUNT(DISTINCT k.name_kpi) AS distinct_kpis_per_lot
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE m.date_record = (
    SELECT MAX(date_record)
    FROM public.measure
)
GROUP BY l.id
ORDER BY l.id;
