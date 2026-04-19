SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
ORDER BY date_record DESC
LIMIT 1
OFFSET 0
;

SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
ORDER BY value ASC
LIMIT 1
OFFSET 0
;

SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
AND date_record = (
    SELECT MAX(date_record)
    FROM public.measure
    WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
)
ORDER BY value ASC
LIMIT 1
OFFSET 0
;

SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
AND date_record = (
    SELECT MAX(date_record)
    FROM public.measure
    WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
)
ORDER BY value ASC
LIMIT 1
;

SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
AND date_record = (
    SELECT MAX(date_record)
    FROM public.measure
    WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
)
ORDER BY value ASC
LIMIT 1;

SELECT lote_id
FROM public.measure
WHERE id_kpi_mea = (SELECT id FROM public.kpi WHERE name_kpi = 'fat')
AND date_record = (
    SELECT MAX(date_record)
    FROM public.me
