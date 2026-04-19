SELECT AVG(m.value) AS media_vaca_mastite
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote C'
  AND k.name_kpi = 'vaca_mastite'
  AND EXTRACT(MONTH FROM m.date_record) = 2
  AND EXTRACT(YEAR FROM m.date_record) = 2026;
