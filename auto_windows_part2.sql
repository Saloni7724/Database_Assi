-- ==========================================
-- TASK 1: DAILY FARE AND PREVIOUS DAY FARE
-- ==========================================

WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
),
daily_lag AS (
    SELECT
        trip_date,
        total_fare_inr,

        LAG(total_fare_inr) OVER (
            ORDER BY trip_date
        ) AS prev_day_fare

    FROM daily
)
SELECT
    trip_date,
    total_fare_inr,
    prev_day_fare,

    total_fare_inr - prev_day_fare AS change_inr

FROM daily_lag
ORDER BY trip_date
LIMIT 15;

-- Expected rows: 15
-- First day's prev_day_fare: NULL
-- First day's change_inr: NULL

-- ==========================================
-- TASK 2: DAYS WHEN NEXT DAY FARE IS BELOW 85%
-- ==========================================

WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
),
daily_lead AS (
    SELECT
        trip_date,
        total_fare_inr,

        LEAD(total_fare_inr) OVER (
            ORDER BY trip_date
        ) AS next_day_fare

    FROM daily
)
SELECT
    trip_date,
    total_fare_inr,
    next_day_fare
FROM daily_lead
WHERE next_day_fare < total_fare_inr * 0.85
ORDER BY trip_date;

-- Number of days returned: 18

-- ==========================================
-- TASK 3: RUNNING TOTAL OF DAILY FARES
-- ==========================================

WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,

    SUM(total_fare_inr) OVER (
        ORDER BY trip_date
    ) AS cumulative_fare_inr

FROM daily
ORDER BY trip_date;

-- Expected rows: 90
-- Last cumulative_fare_inr: 193530
-- Total fare from trips table: 193530

-- ==========================================
-- TASK 4: COMPLETE DAILY FARE REPORT
-- ==========================================

WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
),
daily_report AS (
    SELECT
        trip_date,
        total_fare_inr,

        LAG(total_fare_inr) OVER (
            ORDER BY trip_date
        ) AS prev_day_fare,

        LEAD(total_fare_inr) OVER (
            ORDER BY trip_date
        ) AS next_day_fare,

        SUM(total_fare_inr) OVER (
            ORDER BY trip_date
        ) AS cumulative_fare_inr,

        AVG(total_fare_inr) OVER (
            ORDER BY trip_date
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) AS ma7_fare_inr

    FROM daily
)
SELECT
    trip_date,
    total_fare_inr,
    prev_day_fare,
    next_day_fare,
    cumulative_fare_inr,
    ROUND(ma7_fare_inr, 2) AS ma7_fare_inr
FROM daily_report
ORDER BY trip_date;

