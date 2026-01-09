-- ================================================================
-- COHORT ANALYSIS: Weekly User Retention
-- Business Goal: Measure if users are coming back to the site over time.
-- ================================================================

WITH user_first_seen AS (
    -- Determine the cohort (first week) for each user
    SELECT
        user_id,
        DATE_TRUNC('week', MIN(CAST(event_timestamp AS TIMESTAMP))) AS first_seen_week
    FROM
        raw_events
    GROUP BY
        user_id
),

user_activity AS (
    -- Identify all weeks where users were active
    SELECT DISTINCT
        user_id,
        DATE_TRUNC('week', CAST(event_timestamp AS TIMESTAMP)) AS activity_week
    FROM
        raw_events
)

SELECT
    f.first_seen_week,

    -- Calculate retention period (Weeks since first visit)
    -- Note: Syntax may vary by SQL dialect (DATEDIFF in T-SQL, DATE_DIFF in BigQuery/Postgres)
    FLOOR(DATE_PART('day', a.activity_week - f.first_seen_week) / 7) AS weeks_since_first_seen,

    -- Metrics
    COUNT(DISTINCT f.user_id) AS total_users_in_cohort,
    COUNT(DISTINCT a.user_id) AS active_users_in_period,

    -- Retention Rate
    ROUND(COUNT(DISTINCT a.user_id) * 100.0 / COUNT(DISTINCT f.user_id), 2) AS retention_rate

FROM
    user_first_seen f
JOIN
    user_activity a ON f.user_id = a.user_id
WHERE
    a.activity_week >= f.first_seen_week
GROUP BY
    1, 2
ORDER BY
    1, 2
;
