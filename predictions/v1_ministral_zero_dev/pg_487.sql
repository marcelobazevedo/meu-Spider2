SELECT
    (avg_value)::numeric AS variação_absoluta
FROM
    public.v_lote_kpi_monthly
WHERE
    lote_name = 'Lote B'
    AND name_kpi = 'DEL'
    AND month_start IN (
        DATE_TRUNC('month', '2026-01-01'),
        DATE_TRUNC('month', '2026-02-01')
    )
GROUP BY
    month_start
ORDER BY
    month_start DESC
LIMIT 1
OFFSET 1
HAVING
    COUNT(*) = 2
WITH ORDERS AS (
    SELECT
        avg_value,
        LAG(avg_value) OVER (ORDER BY month_start) AS avg_value_prev
    FROM (
        SELECT avg_value FROM public.v_lote_kpi_monthly
        WHERE lote_name = 'Lote B' AND name_kpi = 'DEL'
        AND month_start IN (
            DATE_TRUNC('month', '2026-01-01'),
            DATE_TRUNC('month', '2026-02-01')
        )
    ) AS subquery
)
SELECT avg_value - avg_value_prev AS variação_absoluta FROM ORDERS WHERE month_start = DATE_TRUNC('month', '2026-02-01');
