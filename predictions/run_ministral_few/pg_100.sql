SELECT l.id AS lote_id, AVG(m1.value * m2.value) AS receita_potencial_media_por_data
FROM public.measure m1
JOIN public.measure m2 ON m1.farm_id = m2.farm_id AND m1.date_record = m2.date_record
JOIN public.farm f ON f.id = m1.farm_id
JOIN public.lote l ON l.id = m1.lote_id
JOIN public.kpi k1 ON k1.id = m1.id_kpi_mea
JOIN public.kpi k2 ON k2.id = m2.id_kpi_mea
JOIN public.dado_complementar dc ON dc.farm_id = f.id AND dc.date_record = m1.date_record
WHERE f.name = 'Parousia'
  AND k1.name_kpi IN ('Producao', 'pro')
  AND k2.name_kpi = 'preco_leite'
GROUP BY l.id
HAVING COUNT(m1.id) = COUNT(m2.id)
ORDER BY receita_potencial_media_por_data DESC
LIMIT 1;
