WITH flat_totals AS (
    SELECT
        flat_id,
        SUM(units_kwh) AS total_units,
        SUM(bill_inr) AS total_bill
    FROM meter_readings
    GROUP BY flat_id
)
SELECT
    ft.flat_id,
    f.tower,
    f.bhk,
    ft.total_units,
    ft.total_bill
FROM flat_totals ft
JOIN flats f ON ft.flat_id = f.flat_id
WHERE ft.total_bill > (
    SELECT AVG(total_bill)
    FROM flat_totals
)
ORDER BY ft.total_bill DESC;

-- Actual flats returned: 19

-- TASK 2: Two CTEs to calculate tower units and overall units
WITH tower_totals AS (
    SELECT
        f.tower,
        SUM(m.units_kwh) AS tower_units
    FROM flats f
    JOIN meter_readings m ON f.flat_id = m.flat_id
    GROUP BY f.tower
),
grand_total AS (
    SELECT SUM(units_kwh) AS all_units
    FROM meter_readings
)
SELECT
    tt.tower,
    tt.tower_units,
    ROUND((tt.tower_units / gt.all_units) * 100, 1) AS share_pct
FROM tower_totals tt
CROSS JOIN grand_total gt
ORDER BY tt.tower;

-- Expected rows: 4

-- TASK 3: Recursive CTE to generate months 1 to 12
WITH RECURSIVE months AS (
    SELECT 1 AS month_no

    UNION ALL

    SELECT month_no + 1
    FROM months
    WHERE month_no < 12
)
SELECT
    months.month_no,
    COALESCE(SUM(m.units_kwh), 0) AS total_units,
    COALESCE(SUM(m.bill_inr), 0) AS total_bill
FROM months
LEFT JOIN meter_readings m
    ON months.month_no = EXTRACT(MONTH FROM m.reading_month)
GROUP BY months.month_no
ORDER BY months.month_no;

