SELECT
    date_trunc('month', occurred_at) AS month,
    count(*) AS events,
    count(DISTINCT client_ip) AS clients
FROM events
WHERE occurred_at >= timestamptz '2026-01-01'
GROUP BY month
ORDER BY month
LIMIT 10;
-- Reviewed 2026-04-23
