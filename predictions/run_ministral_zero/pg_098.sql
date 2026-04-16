SELECT lote_id, farm_id,
       value AS producao_fevereiro,
       LAG(value, 1) OVER (PARTITION BY lote_id ORDER BY date_record) AS producao_janeiro,
       value - LAG(value, 1) OVER (PARTITION BY lote_id ORDER BY date_record) AS variacao_producao
FROM public.measure
WHERE id_kpi_mea IN (
    SELECT id FROM public.kpi
    WHERE name_kpi IN ('Producao', 'pro')
)
AND farm_id IN (
    SELECT id FROM public.farm
    WHERE name = 'Parousia'
)
AND date_record IN (
    SELECT date_record FROM public.measure
    WHERE date_record BETWEEN '2026-01-01' AND '2026-02-29'
    GROUP BY lote_id, date_record
    HAVING COUNT(*) = 1
)
AND date_record IN ('2026-02-01', '2026-01-01')
