SELECT AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS media_janeiro,
       AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) AS media_fevereiro,
       AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) -
       AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS variacao_absoluta
FROM public.measure m
JOIN public.lote l ON l.id = m.lote_id
JOIN public.kpi k ON k.id = m.id_kpi_mea
WHERE l.name = 'Lote A'
  AND k.name_kpi IN ('fat', 'pro')
  AND EXTRACT(YEAR FROM m.date_record) = 2026
  AND EXTRACT(MONTH FROM m.date_record) IN (1, 2)
GROUP BY l.name
ORDER BY l.name;

SELECT variacao_absoluta FROM (
    SELECT AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS media_janeiro,
           AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) AS media_fevereiro,
           AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 2 THEN m.value END) -
           AVG(CASE WHEN EXTRACT(MONTH FROM m.date_record) = 1 THEN m.value END) AS variacao_absoluta
    FROM public.measure m
    JOIN public.lote l ON l.id = m.lote_id
    JOIN public.kpi k ON k.id = m.id_kpi_mea
    WHERE l.name = 'Lote A'
