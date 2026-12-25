-- Zippto Night Owl Analysis
-- M3: Business Questions
-- SQL dialect: DuckDB
-- Run notebook setup cells first.

-- Q01
SELECT COUNT(*) AS total_delivered_orders
FROM orders;

-- Q02
SELECT
    city,
    ROUND(SUM(gmv), 2) AS gross_gmv,
    ROUND(SUM(refund_amount), 2) AS total_refunds,
    ROUND(SUM(gmv - refund_amount), 2) AS net_gmv,
    RANK() OVER (
        ORDER BY SUM(gmv - refund_amount) DESC
    ) AS city_rank
FROM orders
WHERE post_launch = TRUE
GROUP BY city
ORDER BY city_rank;

-- Q03
SELECT
    COUNT(*) AS total_orders,

    COUNT(*) FILTER (
        WHERE is_night = TRUE
    ) AS night_orders,

    COUNT(*) FILTER (
        WHERE is_night = FALSE
    ) AS day_orders,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE is_night = TRUE
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS night_order_share_pct

FROM orders
WHERE post_launch = TRUE;

-- Q04
SELECT
    hour_band,
    COUNT(*) AS total_orders,
    ROUND(AVG(gmv), 2) AS average_gmv
FROM orders
WHERE post_launch = TRUE
GROUP BY hour_band
ORDER BY hour_band;

-- Q05
SELECT
    hour_band,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (
        WHERE delivered_minutes <= promised_minutes
    ) AS on_time_orders,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE delivered_minutes <= promised_minutes
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS on_time_rate_pct
FROM orders
WHERE post_launch = TRUE
GROUP BY hour_band
ORDER BY hour_band;

-- Q06
WITH performance AS (
    SELECT
        hour_band,
        COUNT(*) AS total_orders,
        SUM(cm_before_store_cost) AS cm_before_fixed
    FROM orders
    WHERE post_launch = TRUE
    GROUP BY hour_band
),
fixed_cost AS (
    SELECT SUM(night_store_cost) AS total_fixed_cost
    FROM store_nights
),
combined AS (
    SELECT
        p.*,
        CASE
            WHEN hour_band = 'Night'
            THEN f.total_fixed_cost
            ELSE 0
        END AS store_cost
    FROM performance p
    CROSS JOIN fixed_cost f
)
SELECT
    hour_band,
    total_orders,
    ROUND(cm_before_fixed, 2) AS cm_before_fixed,
    ROUND(store_cost, 2) AS store_cost,
    ROUND(cm_before_fixed - store_cost, 2) AS total_cm,
    ROUND(
        (cm_before_fixed - store_cost)
        / NULLIF(total_orders, 0),
        2
    ) AS cm_per_order
FROM combined
ORDER BY hour_band;

-- Q07
SELECT
    city,
    SUM(order_count) AS total_night_orders,
    ROUND(SUM(night_store_cost), 2) AS store_cost,
    ROUND(SUM(contribution_margin), 2) AS total_cm,
    ROUND(
        SUM(contribution_margin)
        / NULLIF(SUM(order_count), 0),
        2
    ) AS cm_per_order
FROM store_nights
GROUP BY city
ORDER BY cm_per_order ASC;

-- Q08
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS night_orders
    FROM orders
    WHERE post_launch = TRUE
        AND is_night = TRUE
    GROUP BY customer_id
)
SELECT
    COUNT(*) AS unique_night_customers,

    COUNT(*) FILTER (
        WHERE night_orders >= 2
    ) AS repeat_night_customers,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE night_orders >= 2
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS repeat_rate_pct
FROM customer_orders;

-- Q09
SELECT
    hour_band,
    COUNT(*) AS total_orders,
    ROUND(SUM(gmv), 2) AS gross_gmv,
    ROUND(SUM(refund_amount), 2) AS refunded_gmv,
    ROUND(
        100.0 * SUM(refund_amount)
        / NULLIF(SUM(gmv), 0),
        2
    ) AS refund_rate_pct
FROM orders
WHERE post_launch = TRUE
GROUP BY hour_band
ORDER BY hour_band;

-- Q10
SELECT
    CAST(SUM(
        CASE
            WHEN Metric = 'exact_duplicates_removed'
            THEN Value ELSE 0
        END
    ) AS BIGINT) AS exact_duplicates,

    CAST(SUM(
        CASE
            WHEN Metric = 'cross_system_duplicates_removed'
            THEN Value ELSE 0
        END
    ) AS BIGINT) AS cross_system_duplicates,

    CAST(SUM(
        CASE
            WHEN Metric = 'total_duplicates_removed'
            THEN Value ELSE 0
        END
    ) AS BIGINT) AS total_duplicates_removed

FROM cleaning_audit;

-- Q11
SELECT
    CAST(Value AS BIGINT) AS raw_utc_rows
FROM cleaning_audit
WHERE Metric = 'raw_utc_rows';

-- Q12
WITH customer_night_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS night_orders
    FROM orders
    WHERE post_launch = TRUE
        AND is_night = TRUE
    GROUP BY customer_id
),
group_metrics AS (
    SELECT
        e.experiment_group,
        COUNT(*) AS assigned_customers,

        SUM(
            COALESCE(n.night_orders, 0)
        ) AS total_night_orders,

        AVG(
            COALESCE(n.night_orders, 0)
        ) AS orders_per_assigned_user

    FROM experiment e
    LEFT JOIN customer_night_orders n
        ON e.customer_id = n.customer_id
    GROUP BY e.experiment_group
),
control_baseline AS (
    SELECT orders_per_assigned_user AS control_rate
    FROM group_metrics
    WHERE experiment_group = 'control'
)
SELECT
    g.experiment_group,
    g.assigned_customers,
    g.total_night_orders,

    ROUND(
        g.orders_per_assigned_user, 4
    ) AS orders_per_assigned_user,

    ROUND(
        100.0 * (
            g.orders_per_assigned_user
            / NULLIF(c.control_rate, 0) - 1
        ),
        2
    ) AS lift_vs_control_pct

FROM group_metrics g
CROSS JOIN control_baseline c
ORDER BY g.experiment_group;

