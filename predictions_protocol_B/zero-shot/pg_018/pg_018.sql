SELECT k.name_kpi
FROM kpi k
LEFT JOIN measure m ON k.id = m.id_kpi_mea
GROUP BY k.name_kpi
HAVING COUNT(CASE WHEN m.value = 0 THEN 1 END) = 0;