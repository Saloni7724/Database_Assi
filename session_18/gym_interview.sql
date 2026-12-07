USE gym_db;

-- TASK 2.1: MEMBERS WHO NEVER VISITED THE GYM
-- Actual result: 40 rows

SELECT
    m.member_id,
    m.member_name,
    m.email
FROM members m
LEFT JOIN visits v
    ON m.member_id = v.member_id
WHERE v.visit_id IS NULL
ORDER BY m.member_id;


-- TASK 2.2: SECOND-HIGHEST PLAN FEE
-- Actual result: 3900

SELECT MAX(fee_inr) AS second_highest_fee
FROM plans
WHERE fee_inr < (
    SELECT MAX(fee_inr)
    FROM plans
);


-- TASK 2.3: EMAILS SHARED BY MORE THAN ONE MEMBER
-- Actual result: 5 rows

SELECT
    email,
    COUNT(*) AS member_count
FROM members
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY email;