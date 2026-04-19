WITH latest AS (
  SELECT MAX(data_ref) AS max_date
  FROM public.dado_complementar
)
SELECT
  dc.value AS gordura,
  dc.value AS proteina,
  dc.value AS ccs,
  dc.value AS cbt,
  dc.value AS preco
FROM public.dado_complementar dc
JOIN latest l ON dc.data_ref = l.max_date
WHERE dc.atributo IN ('gordura', 'proteina', 'ccs', 'cbt', 'preco')
