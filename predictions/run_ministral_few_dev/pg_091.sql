WITH latest_values AS (
  SELECT
    atributo,
    value AS current_value,
    data_ref AS current_date,
    LAG(value) OVER (PARTITION BY atributo ORDER BY data_ref) AS previous_value,
    LAG(data_ref) OVER (PARTITION BY atributo ORDER BY data_ref) AS previous_date
  FROM public.dado_complementar
  WHERE atributo IN ('preco', 'gordura', 'proteina')
),
filtered AS (
  SELECT
    atributo,
    current_value,
    previous_value,
    current_date,
    previous_date,
    (current_value - previous_value) AS difference
  FROM latest_values
  WHERE previous_value IS NOT NULL
)
SELECT atributo, current_value, previous_value, difference
FROM filtered
ORDER BY atributo;
