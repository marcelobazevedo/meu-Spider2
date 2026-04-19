SELECT SUM(m.value) FROM public.measure m JOIN public.lote l ON m.lote_id = l.id JOIN public.kpi k ON m.id_kpi_mea = k.id WHERE l.name = 'B' AND k.name_kpi = 'fat' AND m.date_record >= '2026-
