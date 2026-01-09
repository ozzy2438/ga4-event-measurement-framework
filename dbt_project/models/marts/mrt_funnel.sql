with sessions as (
    select * from {{ ref('fct_sessions') }}
)

select
    'B2B Demo Request Funnel' as funnel_name,
    count(distinct session_id) as total_sessions,
    sum(has_viewed_pricing) as sessions_viewed_pricing,
    sum(has_started_demo_form) as sessions_started_form,
    sum(has_submitted_demo_form) as sessions_submitted_form,

    -- Conversion Rates
    round(sum(has_viewed_pricing) * 100.0 / count(distinct session_id), 2) as overall_pricing_view_rate,
    round(sum(has_started_demo_form) * 100.0 / sum(has_viewed_pricing), 2) as pricing_to_form_rate,
    round(sum(has_submitted_demo_form) * 100.0 / sum(has_started_demo_form), 2) as form_completion_rate,
    round(sum(has_submitted_demo_form) * 100.0 / count(distinct session_id), 2) as overall_conversion_rate

from sessions
