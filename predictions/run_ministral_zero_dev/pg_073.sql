SELECT ABS(SUM(CASE WHEN m1.date_record = '2026-02-01' THEN m1.value ELSE 0 END) - SUM(CASE WHEN m2.date_record = '2026-01-01' THEN m2.value ELSE 0 END)) AS Feed_Cost_variation
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.kpi k ON m1.id_kpi_mea = k.id AND k.name_kpi = 'Feed Cost'
JOIN public.farm f ON m1.farm_id = f.id AND f.name = 'Parousia';
