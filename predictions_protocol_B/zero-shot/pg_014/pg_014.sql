SELECT date_record, COUNT(*) AS record_count
FROM measure
GROUP BY date_record
ORDER BY record_count ASC
LIMIT 1;