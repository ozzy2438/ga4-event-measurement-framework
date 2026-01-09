with source as (
    select * from {{ ref('events') }}
),

renamed as (
    select
        -- Identifiers
        user_id,
        session_id,

        -- Timestamps
        event_timestamp as event_at,

        -- Event Details
        event_name,
        page_location,
        cta_location,
        form_id,

        -- User Properties
        case when user_qualified = 'True' then true else false end as is_qualified,

        -- Device & Traffic
        device_category,
        utm_source,
        utm_medium

    from source
)

select * from renamed
