SELECT lote_id,
       AVG(value) FILTER (WHERE kpi.name_kpi = 'Producao') / NULLIF(AVG(value) FILTER (WHERE kpi.name_kpi = 'Consumo'), 0) AS ratio
FROM public.measure
WHERE farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia')
  AND date_record IN (
      SELECT date_record
      FROM public.measure
      WHERE farm_id = (SELECT id FROM public.farm WHERE name = 'Parousia')
        AND id_kpi_mea IN (
            SELECT id FROM public.kpi WHERE name_kpi IN ('Producao', 'Consumo')
        )
      GROUP BY date_record
      HAVING COUNT(DISTINCT id_kpi_mea) = 2
  )
GROUP BY lote_id
ORDER BY ratio DESC
LIMIT 1;
