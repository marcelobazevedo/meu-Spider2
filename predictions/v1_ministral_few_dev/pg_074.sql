SELECT ROUND(AVG(feb.value) - AVG(jan.value), 4) AS variação_absoluta
FROM public.measure jan
JOIN public.measure feb ON jan.farm_id = feb.farm_id AND jan.lote_id = feb.lote_id AND jan.id_kpi_mea = feb.id_kpi_mea
JOIN public.kpi k ON k.id = jan.id_kpi_mea
JOIN public.farm f ON f.id = jan.farm_id
WHERE k.name_kpi = 'DEL'
  AND f.name = 'Parousia'
  AND jan.date_record >= DATE '2026-01-01' AND jan.date_record < DATE '2026-02-01'
  AND feb.date_record >= DATE '2026-02-01' AND feb.date_record < DATE '2026-03-01';
