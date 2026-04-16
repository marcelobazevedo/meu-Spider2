SELECT l.id AS lote_id
FROM public.measure m
JOIN public.farm f ON f.id = m.farm_id
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k_fat ON k_fat.id = m.id_kpi_mea AND k_fat.name_kpi = 'fat'
JOIN public.kpi k_pro ON k_pro.id = m.id_kpi_mea AND k_pro.name_kpi = 'pro'
WHERE f.name = 'Parousia'
GROUP BY l.id
HAVING AVG(m.value) FILTER (WHERE k_fat.id = m.id_kpi_mea) / AVG(m.value) FILTER (WHERE k_pro.id = m.id_kpi_mea) = (
    SELECT MAX(AVG(m1.value) FILTER (WHERE k_fat.id = m1.id_kpi_mea) / AVG(m1.value) FILTER (WHERE k_pro.id = m1.id_kpi_mea))
    FROM public.measure m1
    JOIN public.farm f1 ON f1.id = m1.farm_id
    JOIN public.lote l1 ON l1.id = m1.lote_id
    JOIN public.kpi k_fat1 ON k_fat1.id = m1.id_kpi_mea AND k_fat1.name_kpi = 'fat'
    JOIN public.kpi k_pro1 ON k_pro1.id = m1.id_kpi_mea AND k_pro1.name_kpi = 'pro'
    WHERE f1.name = 'Parousia'
    GROUP BY l1.id
)
