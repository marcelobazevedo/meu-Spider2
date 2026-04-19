SELECT l.id AS lote_id, AVG(m1.value * m2.value) AS receita_potencial_media_por_data
FROM public.measure m1
JOIN public.measure m2 ON m1.farm_id = m2.farm_id AND m1.lote_id = m2.lote_id
JOIN public.farm f ON f.id = m1.farm_id
JOIN public.lote l ON l.id = m1.lote_id
JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
WHERE f.name = 'Parousia'
  AND k1.name_kpi IN ('Producao', 'pro')
  AND k2.name_kpi = 'preco_leite'
  AND m1.date_record = m2.date_record
GROUP BY l.id
HAVING AVG(m1.value * m2.value) = (
    SELECT MAX(avg_receita)
    FROM (
        SELECT l.id AS lote_id, AVG(m1.value * m2.value) AS avg_receita
        FROM public.measure m1
        JOIN public.measure m2 ON m1.farm_id = m2.farm_id AND m1.lote_id = m2.lote_id
        JOIN public.farm f ON f.id = m1.farm_id
        JOIN public.lote l ON l.id = m1.lote_id
        JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
        JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
        WHERE f.name = 'Parousia'
          AND k1.name_kpi IN ('Producao', 'pro')
          AND k2.name_kpi = 'preco_leite'
          AND
