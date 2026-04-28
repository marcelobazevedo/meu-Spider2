WITH ranked_values AS (
    SELECT l.name AS lote,
           m.date_record AS data,
           m.value AS valor,
           ROW_NUMBER() OVER (ORDER BY m.value DESC) as rn
    FROM public.measure m
    JOIN public.farm f ON f.id = m.farm_id
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    JOIN public.lote l ON l.id = m.lote_id
    WHERE f.name = 'Aroeira'
      AND k.name_kpi = 'Total Feed Cost'
      AND m.date_record >= DATE '2026-02-01'
      AND m.date_record < DATE '2026-03-01'
)
SELECT lote, data, valor
FROM ranked_values
WHERE rn <= 5;