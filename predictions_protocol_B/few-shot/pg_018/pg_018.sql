SELECT k.name_kpi AS indicador
FROM public.kpi k
LEFT JOIN public.measure m ON m.id_kpi_mea = k.id
WHERE m.value IS NOT NULL AND m.value <> 0
GROUP BY k.name_kpi;