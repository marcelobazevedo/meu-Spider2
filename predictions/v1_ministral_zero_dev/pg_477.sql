SELECT
    profile->>'region' AS region,
    COUNT(*) AS count
FROM
    public.lote_profile
GROUP BY
    profile->>'region'
