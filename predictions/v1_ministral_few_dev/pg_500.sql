SELECT AVG(vme.quality_score) AS avg_quality_score
FROM public.v_measure_enriched vme
JOIN public.kpi k ON k.id = vme.id_kpi_mea
WHERE k.name_kpi = 'Feed Cost'
  AND l.name = 'Lote N'
  AND vme.date_record BETWEEN '2026-01-01' AND '2026-02-29'
  AND vme.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote N');
