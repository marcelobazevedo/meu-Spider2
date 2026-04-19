SELECT kpi.name_kpi, AVG(v_measure_enriched.quality_score) AS avg_quality_score
FROM public.v_measure_enriched
JOIN public.kpi ON v_measure_enriched.id_kpi_mea = kpi.id
WHERE EXTRACT(MONTH FROM v_measure_enriched.date_record) = 2
  AND EXTRACT(YEAR FROM v_measure_enriched.date_record) = 2026
GROUP BY kpi.name_kpi
ORDER BY avg_quality_score DESC
LIMIT 1;
