SELECT MIN(value) FROM public.measure m JOIN public.kpi k ON m.id_kpi_mea = k.id JOIN public.lote l ON m.lote_id = l.id WHERE l.name = 'B' AND k.name_kpi = 'vaca_mastite' AND date_record >= '2026-01-
