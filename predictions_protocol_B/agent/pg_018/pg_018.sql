SELECT k.name_kpi
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'IoFC / litro'
AND m.value <> 0
GROUP BY k.name_kpi ORDER BY 1;