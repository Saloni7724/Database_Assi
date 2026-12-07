flat_totals AS (
    SELECT
        f.flat_id,
        f.tower,
        SUM(m.units_kwh) AS total_units,
        SUM(m.bill_inr) AS total_bill
    FROM flats f
    JOIN meter_readings m
        ON f.flat_id = m.flat_id
    GROUP BY f.flat_id, f.tower
),

tower_totals AS (
    SELECT
        tower,
        SUM(total_units) AS tower_units
    FROM flat_totals
    GROUP BY tower
)

SELECT
    ft.flat_id,
    ft.tower,
    ft.total_units,
    ROUND(
        (ft.total_units / tt.tower_units) * 100,
        1
    ) AS flat_share_pct
FROM flat_totals ft
JOIN tower_totals tt
    ON ft.tower = tt.tower
ORDER BY flat_share_pct DESC
LIMIT 5;

