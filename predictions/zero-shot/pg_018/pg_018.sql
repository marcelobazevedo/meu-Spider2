SELECT DISTINCT k.name_kpi
FROM measure m
JOIN kpi k ON k.id = m.id_kpi_mea
WHERE m.value <> 0
  AND k.name_kpi IN (
    'Producao', 'Consumo', 'consumo_medio', 'Receita do Leite',
    'preco_leite', 'Feed Cost', 'Feed Efficiency', 'DEL', 'Marmitas',
    'Total Feed Cost', 'vaca_mastite', 'fat', 'pro'
  )
ORDER BY k.name_kpi;