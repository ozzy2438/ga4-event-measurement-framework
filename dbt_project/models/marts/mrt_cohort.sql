with events as (
    select * from {{ ref('stg_events') }}
),

user_first_seen as (
    select
        user_id,
        date_trunc('week', min(event_at)) as first_seen_week
    from events
    group by 1
),

user_activity as (
    select distinct
        user_id,
        date_trunc('week', event_at) as activity_week
    from events
)

select
    f.first_seen_week,
    -- Calculate weeks since first seen
    date_diff('week', f.first_seen_week, a.activity_week) as weeks_since_first_seen,
    count(distinct f.user_id) as total_users_in_cohort,
    count(distinct a.user_id) as active_users

from user_first_seen f
join user_activity a on f.user_id = a.user_id
where activity_week >= first_seen_week
group by 1, 2
order by 1, 2
