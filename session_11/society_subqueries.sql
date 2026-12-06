
SELECT
    reading_id,
    flat_id,
    reading_month,
    units_kwh,
    bill_inr
FROM meter_readings
WHERE units_kwh > (
    SELECT AVG(units_kwh)
    FROM meter_readings
)
ORDER BY units_kwh DESC;

-- Actual rows returned: 239

-- =========================================
-- TASK 2: NESTED SUBQUERY WITH IN AND HAVING
-- =========================================

SELECT
    f.flat_id,
    f.tower,
    f.bhk
FROM flats f
WHERE f.flat_id IN (
    SELECT m.flat_id
    FROM meter_readings m
    GROUP BY m.flat_id
    HAVING SUM(m.bill_inr) > (
        SELECT
            SUM(bill_inr) / COUNT(DISTINCT flat_id)
        FROM meter_readings
    )
)
ORDER BY f.flat_id;

-- Actual flats returned: 19

-- =========================================
-- TASK 3: SUBQUERY IN SELECT LIST
-- =========================================

SELECT
    f.flat_id,
    f.tower,
    (
        SELECT SUM(m.units_kwh)
        FROM meter_readings m
        WHERE m.flat_id = f.flat_id
    ) AS total_units
FROM flats f
ORDER BY f.flat_id;

-- Number of flats displayed: 50
-- Sum of all 50 total_units values: 154949

-- =========================================
-- TASK 3: VERIFY TOTAL UNITS
-- =========================================

SELECT
    SUM(units_kwh) AS total_meter_units
FROM meter_readings;

-- Total units from meter_readings: 154949

-- =========================================
-- EXTRA CHECK: SUM OF ALL FLAT TOTALS
-- =========================================

SELECT
    SUM(
        (
            SELECT SUM(m.units_kwh)
            FROM meter_readings m
            WHERE m.flat_id = f.flat_id
        )
    ) AS sum_of_flat_total_units
FROM flats f;

-- Sum of flat totals: 154949
