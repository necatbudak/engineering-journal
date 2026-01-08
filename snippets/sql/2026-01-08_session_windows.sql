WITH ordered AS (
    SELECT
        session_id,
        occurred_at,
        LAG(occurred_at) OVER (PARTITION BY session_id ORDER BY occurred_at) AS previous_at
    FROM events
    WHERE action IN ('login', 'download', 'logout')
)
SELECT session_id, occurred_at
FROM ordered
WHERE previous_at IS NULL OR occurred_at - previous_at > interval '30 minutes';
-- Reviewed 2026-01-08
