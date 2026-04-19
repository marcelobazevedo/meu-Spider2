SELECT AVG(quality_score) AS quality_score
FROM public.v_measure_enriched
WHERE date_record BETWEEN '2026-01-01' AND '2026-02-29'
AND id_kpi_mea IN (
    SELECT id FROM public.kpi
    WHERE name_kpi = 'Feed Cost'
)
AND lote_id IN (
    SELECT id FROM public.lote
    WHERE name = 'Lote N'
)
