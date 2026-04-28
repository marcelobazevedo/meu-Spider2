SELECT atributo,
       value AS valor_mais_recente,
       data_ref
FROM (
  SELECT DISTINCT ON (atributo)
    atributo,
    value,
    data_ref
  FROM public.dado_complementar
  ORDER BY atributo, data_ref DESC
) d
ORDER BY valor_mais_recente DESC
LIMIT 5;