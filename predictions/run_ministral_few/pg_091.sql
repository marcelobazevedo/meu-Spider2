WITH latest_values AS (
  SELECT
    atributo,
    MAX(data_ref) AS data_ref
  FROM public.dado_complementar
  GROUP BY atributo
),
previous_values AS (
  SELECT
    atributo,
    MAX(CASE WHEN data_ref < l.data_ref THEN data_ref END) AS data_ref
  FROM public.dado_complementar d
  JOIN latest_values l ON d.atributo = l.atributo
  GROUP BY atributo
),
current AS (
  SELECT
    d.atributo,
    d.value AS current_value,
    p.value AS previous_value,
    d.data_ref AS current_date,
    p.data_ref AS previous_date
  FROM public.dado_complementar d
  JOIN latest_values l ON d.atributo = l.atributo AND d.data_ref = l.data_ref
  JOIN public.dado_complementar p ON d.atributo = p.atributo AND p.data_ref = (
    SELECT MAX(data_ref)
    FROM public.dado_complementar
    WHERE atributo = d.atributo AND data_ref < d.data_ref
  )
  WHERE d.atributo IN ('preco', 'gordura', 'proteina')
)
SELECT
  atributo,
  current_value,
  previous_value,
  current_value - previous_value AS diferenca
FROM current
ORDER BY atributo;
