WITH latest AS (
  SELECT MAX(data_ref) AS max_date
  FROM public.dado_complementar
)
SELECT
  MAX(CASE WHEN atributo = 'gordura' THEN value END) AS gordura,
  MAX(CASE WHEN atributo = 'proteina' THEN value END) AS proteina,
  MAX(CASE WHEN atributo = 'ccs' THEN value END) AS ccs,
  MAX(CASE WHEN atributo = 'cbt' THEN value END) AS cbt,
  MAX(CASE WHEN atributo = 'preco' THEN value END) AS preco
FROM public.dado_complementar
WHERE data_ref = (SELECT max_date FROM latest)
GROUP BY data_ref;
