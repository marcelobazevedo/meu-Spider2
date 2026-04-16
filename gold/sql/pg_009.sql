SELECT k.id AS kpi_id, k.name_kpi, COUNT(m.*) AS measure_count FROM public.kpi k JOIN public.measure m ON m.id_kpi_mea = k.id GROUP BY k.id, k.name_kpi ORDER BY k.id;
