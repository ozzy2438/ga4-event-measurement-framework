-- ================================================================
-- FUNNEL ANALYSIS: Visitor -> Form Start -> Form Submit
-- Business Goal: Identify drop-off points in the demo request flow.
-- ================================================================

WITH funnel_events AS (
    SELECT
        user_id,
        session_id,
        -- Check if user is qualified (ICP)
        MAX(CASE WHEN user_qualified = 'True' THEN 1 ELSE 0 END) AS is_qualified,

        -- Funnel Steps (Binary flags per session)
        MAX(CASE WHEN event_name = 'view_page_pricing' THEN 1 ELSE 0 END) AS step_1_view_pricing,
        MAX(CASE WHEN event_name = 'start_form_demo' THEN 1 ELSE 0 END) AS step_2_start_form,
        MAX(CASE WHEN event_name = 'submit_form_demo' THEN 1 ELSE 0 END) AS step_3_submit_form
    FROM
        raw_events -- Assuming table name is 'raw_events'
    GROUP BY
        user_id,
        session_id
)

SELECT
    'Demo Request Funnel' AS funnel_name,
    COUNT(DISTINCT session_id) AS total_sessions,

    -- Step Counts
    SUM(step_1_view_pricing) AS viewed_pricing,
    SUM(step_2_start_form) AS started_form,
    SUM(step_3_submit_form) AS submitted_form,

    -- Conversion Rates (Step-to-Step)
    ROUND(SUM(step_2_start_form) * 100.0 / NULLIF(SUM(step_1_view_pricing), 0), 2) AS pricing_to_start_rate,
    ROUND(SUM(step_3_submit_form) * 100.0 / NULLIF(SUM(step_2_start_form), 0), 2) AS start_to_submit_rate,

    -- Overall Conversion
    ROUND(SUM(step_3_submit_form) * 100.0 / COUNT(DISTINCT session_id), 2) AS session_conversion_rate

FROM
    funnel_events
WHERE
    is_qualified = 1 -- Filtering for Qualified Traffic only (Optional)
;
