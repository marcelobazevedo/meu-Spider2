SELECT k.name_kpi, m.value 
FROM measure m 
JOIN kpi k ON k.id = m.id_kpi_mea 
WHERE k.name_kpi = 'IoFC / litro' 
ORDER BY m.value DESC 
LIMIT 5;