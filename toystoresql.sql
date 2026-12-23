with cte_orders as (
    Select
        left(created_at, 7) as created_month
        , sum(items_purchased) as total_items_purchased
        , sum(price_usd) as total_sales
        , sum(cogs_usd) as total_cogs
        , count(distinct order_id) as total_orders
        , count(distinct website_session_id) as total_website_sessions_w_orders
    From toydb.orders
    group by 1
),
cte_sessions as (
    Select
        left(created_at, 7) as created_month
        , count(distinct website_session_id) as total_website_sessions
        , count(distinct user_id) as total_users
        , count(distinct case when is_repeat_session = 0 then user_id end) as total_new_users
    From toydb.website_sessions
    group by 1
)
Select
    o.created_month
    , o.total_items_purchased
    , o.total_sales
    , o.total_cogs
    , o.total_orders
    , o.total_website_sessions_w_orders
    , s.total_website_sessions
    , s.total_users
    , s.total_new_users
From cte_orders o
Join cte_sessions s
    on o.created_month = s.created_month;