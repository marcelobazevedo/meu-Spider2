SELECT ABS(AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) -
           AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END)) AS variation
FROM public.measure m
JOIN public.kpi k ON m.id_kpi_mea = k.id
JOIN public.farm f ON m.farm_id = f.id
WHERE k.name_kpi = 'DEL'
AND f.name = 'Parousia'
AND EXTRACT(YEAR FROM m.date_record) = 2026;
