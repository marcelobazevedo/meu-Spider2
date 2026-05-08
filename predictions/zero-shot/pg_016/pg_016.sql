SELECT k.name_kpi, COUNT(*) AS registro_count
FROM measure m
JOIN kpi k ON m.id_kpi_mea = k.id
GROUP BY k.name_kpi
HAVING COUNT(*) > 50;