WITH recent_measures AS (
    SELECT 
        m.lote_id,
        m.value AS feed_efficiency_mais_recente,
        m.date_record AS data_registro,
        ROW_NUMBER() OVER (PARTITION BY m.lote_id ORDER BY m.date_record DESC) as rn
    FROM public.measure m
    JOIN public.farm f ON f.id = m.farm_id
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    WHERE f.name = 'Aroeira'
      AND k.name_kpi = 'Feed Efficiency'
)
SELECT 
    l.name AS lote,
    rm.feed_efficiency_mais_recente,
    rm.data_registro
FROM recent_measures rm
JOIN public.lote l ON l.id = rm.lote_id
WHERE rm.rn = 1
ORDER BY l.name, rm.data_registro DESC;