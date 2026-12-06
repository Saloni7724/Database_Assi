

SELECT
    r.reg_id,
    s.student_name,
    e.event_name,
    e.fee_inr,
    r.reg_date
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
ORDER BY r.reg_id;

-- Actual rows returned: 25
-- Expected: 200


-- =========================================
-- TASK 2: LEFT JOIN
-- =========================================

SELECT
    s.student_id,
    s.student_name
FROM students s
LEFT JOIN registrations r
    ON s.student_id = r.student_id
WHERE r.reg_id IS NULL
ORDER BY s.student_id;

-- Actual rows returned: 10
-- Expected: 10
-- Student IDs: 51, 52, 53, 54, 55, 56, 57, 58, 59, 60

-- =========================================
-- TASK 3: RIGHT JOIN
-- =========================================

SELECT
    e.event_id,
    e.event_name
FROM registrations r
RIGHT JOIN events e
    ON r.event_id = e.event_id
WHERE r.reg_id IS NULL
ORDER BY e.event_id;

-- Actual rows returned: 2
-- Expected: 2
-- Event IDs: 7 and 8