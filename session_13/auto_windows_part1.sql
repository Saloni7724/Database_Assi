-- ==========================================
-- TASK 2: 20 MOST EXPENSIVE TRIPS
-- ==========================================

SELECT
    trip_id,
    distance_km,
    fare_inr,

    ROUND(AVG(fare_inr) OVER (), 2) AS avg_fare_all,

    ROUND(
        fare_inr - AVG(fare_inr) OVER (),
        2
    ) AS diff_from_avg

FROM trips
ORDER BY fare_inr DESC, trip_id
LIMIT 20;

-- Expected rows: 20
-- ==========================================
-- TASK 3: RANK THE 15 LONGEST TRIPS
-- ==========================================

SELECT
    trip_id,
    distance_km,

    ROW_NUMBER() OVER (
        ORDER BY distance_km DESC, trip_id
    ) AS row_num,

    RANK() OVER (
        ORDER BY distance_km DESC
    ) AS rnk,

    DENSE_RANK() OVER (
        ORDER BY distance_km DESC
    ) AS dense_rnk

FROM trips
ORDER BY distance_km DESC, trip_id
LIMIT 15;

-- Expected rows: 15
-- ==========================================
-- TASK 4: TOP 3 HIGHEST-EARNING DRIVERS
-- ==========================================

WITH driver_totals AS (
    SELECT
        d.driver_id,
        d.driver_name,
        d.city,
        SUM(t.fare_inr) AS total_fare
    FROM drivers d
    JOIN trips t
        ON d.driver_id = t.driver_id
    GROUP BY
        d.driver_id,
        d.driver_name,
        d.city
),

ranked_drivers AS (
    SELECT
        driver_id,
        driver_name,
        city,
        total_fare,

        ROW_NUMBER() OVER (
            PARTITION BY city
            ORDER BY total_fare DESC, driver_id
        ) AS row_num

    FROM driver_totals
)

SELECT
    driver_id,
    driver_name,
    city,
    total_fare,
    row_num
FROM ranked_drivers
WHERE row_num BETWEEN 1 AND 3
ORDER BY city, row_num;

-- Expected rows: 12

