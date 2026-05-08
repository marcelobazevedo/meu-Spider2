SELECT
  k.name_kpi AS indicador,
  MAX(m.date_record) AS ultimo_dia_registro
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
ORDER BY k.name_kpi;