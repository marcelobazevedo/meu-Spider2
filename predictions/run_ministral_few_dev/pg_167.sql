SELECT AVG(m1.value) FILTER (WHERE m1.date_record = '2026-01-01') AS media_janeiro,
       AVG(m2.value) FILTER (WHERE m2.date_record = '2026-02-01') AS media_fevereiro,
       AVG(m2.value) FILTER (WHERE m2.date_record = '2026-02-01') - AVG(m1.value) FILTER (WHERE m1.date_record = '2026-01-01') AS variacao_absoluta
FROM public.measure m1
JOIN public.measure m2 ON m1.lote_id = m2.lote_id AND m1.farm_id = m2.farm_id
JOIN public.kpi k ON k.id = m1.id_kpi_mea AND k.name_kpi = 'fat'
WHERE m1.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
  AND m2.lote_id IN (SELECT id FROM public.lote WHERE name = 'Lote A')
  AND m1.date_record BETWEEN '2026-01-01' AND '2026-01-31'
  AND m2.date_record BETWEEN '2026-02-01' AND '2026-02-29';
