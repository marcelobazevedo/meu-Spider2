SELECT MIN(m.value) FROM public.measure m JOIN public.kpi k ON m.id_kpi_mea = k.id JOIN public.lote l ON m.lote_id = l.id WHERE l.name = 'C'
