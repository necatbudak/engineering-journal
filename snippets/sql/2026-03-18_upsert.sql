INSERT INTO indicators (value, kind, first_seen)
VALUES ('198.51.100.7', 'ip', now())
ON CONFLICT (value) DO UPDATE
SET last_seen = now()
RETURNING value, kind;
-- Reviewed 2026-03-18
