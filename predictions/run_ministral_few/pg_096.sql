SELECT l.id AS lote_id
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.farm f ON f.id = m1.farm_id
JOIN public.lote l ON l.id = m1.lote_id
JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k1.name_kpi = 'Feed Cost'
  AND k2.name_kpi = 'Producao'
  AND EXISTS (
      SELECT 1 FROM public.measure m3
      WHERE m3.lote_id = m1.lote_id AND m3.farm_id = m1.farm_id
        AND m3.id_kpi_mea IN (
            SELECT id FROM public.kpi WHERE name_kpi IN ('Feed Cost', 'Producao')
        )
        AND m3.date_record = m1.date_record
  )
GROUP BY l.id
HAVING AVG(m1.value / NULLIF(m2.value, 0)) = (
    SELECT MIN(AVG(m1.value / NULLIF(m2.value, 0)))
    FROM public.measure m1
    JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
    JOIN public.farm f ON f.id = m1.farm_id
    JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
    JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
    WHERE f.name = 'Parousia'
      AND k1.name_kpi = 'Feed Cost
