WITH first_last_preco AS (
  SELECT
    MIN(data_ref) AS primeira_ref,
    MAX(data_ref) AS ultima_ref,
    FIRST_VALUE(value) OVER (ORDER BY data_ref) AS primeiro_valor,
    LAST_VALUE(value) OVER (ORDER BY data_ref ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS ultimo_valor
  FROM public.dado_complementar
  WHERE atributo = 'preco'
)
SELECT
  primeira_ref AS primeira_referencia,
  primeiro_valor AS primeiro_valor,
  ultima_ref AS ultima_referencia,
  ultimo_valor AS ultimo_valor,
  (ultimo_valor - primeiro_valor) AS diferenca;
