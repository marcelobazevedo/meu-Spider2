SELECT AVG(m.value) AS media_volume_produzido_fev
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE f.name = 'Aroeira'
  AND k.name_kpi = 'Volume Produzido'
  AND m.date_record >= DATE '2026-02-01'
  AND m.date_record < DATE '2026-03-01';