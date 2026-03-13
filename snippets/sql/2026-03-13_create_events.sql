CREATE TABLE events (
    id          BIGSERIAL PRIMARY KEY,
    occurred_at TIMESTAMPTZ NOT NULL,
    source      TEXT        NOT NULL,
    client_ip   INET,
    action      TEXT        NOT NULL
);

CREATE INDEX events_occurred_at_idx ON events (occurred_at DESC);

-- Most active client addresses in the last day.
SELECT client_ip, count(*) AS hits
FROM events
WHERE occurred_at > now() - interval '1 day'
GROUP BY client_ip
ORDER BY hits DESC
LIMIT 20;
-- Reviewed 2026-03-13
