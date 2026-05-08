SELECT AVG(m.value) AS media_valor
FROM measure m
JOIN farm f ON m.farm_id = f.id
WHERE f.name = 'Parousia';