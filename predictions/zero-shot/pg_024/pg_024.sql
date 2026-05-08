WITH kpi_amplitude AS (
    SELECT 
        k.name_kpi,
        MAX(m.value) - MIN(m.value) AS amplitude
    FROM measure m
    JOIN kpi k ON k.id = m.id_kpi_mea
    WHERE k.name_kpi IN ('Producao', 'Consumo', 'consumo_medio', 'Receita do Leite', 'preco_leite', 'Feed Cost', 'Feed Efficiency', 'DEL', 'Marmitas', 'Total Feed Cost', 'vaca_mastite', 'fat', 'pro')
    GROUP BY k.name_kpi
)
SELECT name_kpi
FROM kpi_amplitude
ORDER BY amplitude ASC
LIMIT 1;