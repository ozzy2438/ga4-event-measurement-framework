with events as (
    select * from {{ ref('stg_events') }}
),

session_aggs as (
    select
        session_id,
        user_id,
        min(event_at) as session_start_at,
        max(event_at) as session_end_at,

        -- Traffic & Device (Taking the first non-null or max if consistent)
        max(utm_source) as utm_source,
        max(utm_medium) as utm_medium,
        max(device_category) as device_category,

        -- User Prop
        max(is_qualified) as is_user_qualified,

        -- Funnel Steps (Binary 1/0)
        max(case when event_name = 'view_page_pricing' then 1 else 0 end) as has_viewed_pricing,
        max(case when event_name = 'start_form_demo' then 1 else 0 end) as has_started_demo_form,
        max(case when event_name = 'submit_form_demo' then 1 else 0 end) as has_submitted_demo_form

    from events
    group by 1, 2
)

select
    *,
    date_diff('minute', session_start_at, session_end_at) as session_duration_minutes
from session_aggs
