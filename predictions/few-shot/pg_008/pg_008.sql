SELECT
  d.atributo AS indicador,
  COUNT(DISTINCT d.data_ref) AS dias_com_registros
FROM public.dado_complementar d
GROUP BY d.atributo
ORDER BY d.atributo;