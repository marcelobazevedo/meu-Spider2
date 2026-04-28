SELECT DISTINCT ON (m.lote_id) 
    m.lote_id AS lote, 
    m.value AS valor, 
    m.date_record AS data
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE k.name_kpi = 'preco_leite'
ORDER BY m.lote_id, m.date_record DESC;