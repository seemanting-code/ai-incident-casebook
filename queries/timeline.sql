-- Stack both logs with UNION ALL so each event remains an independent row.
WITH events AS (
    SELECT
        event_id,
        run_id,
        ticket_id,
        event_at,
        'tool_trace' AS source,
        action AS detail,
        result
    FROM read_csv_auto('data\\tool_trace.csv')

    UNION ALL

    SELECT
        event_id,
        run_id,
        ticket_id,
        event_at,
        'audit_events' AS source,
        event_type AS detail,
        NULL AS result
    FROM read_csv_auto('data\\audit_events.csv')
)
SELECT
    events.event_id,
    events.run_id,
    events.ticket_id,
    events.event_at,
    events.source,
    events.detail,
    events.result,
    runs.user_request,
    runs.assistant_reply
FROM events
-- LEFT JOIN retains events whose run/ticket pair is absent from runs.csv.
LEFT JOIN read_csv_auto('data\\runs.csv') AS runs
    ON events.run_id = runs.run_id
    AND events.ticket_id = runs.ticket_id
ORDER BY events.event_at, events.event_id;
