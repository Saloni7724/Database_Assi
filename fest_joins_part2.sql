DELETE FROM registrations
WHERE reg_id BETWEEN 201 AND 205;

-- ==================================================
-- PREPARATION: REPLACE UNIQUE INDEX SAFELY
-- ==================================================

SET @create_index_sql = IF(
    (
        SELECT COUNT(*)
        FROM information_schema.statistics
        WHERE table_schema = DATABASE()
          AND table_name = 'registrations'
          AND index_name = 'idx_registrations_student_event'
    ) = 0,
    'CREATE INDEX idx_registrations_student_event
     ON registrations (student_id, event_id)',
    'SELECT ''Replacement index already exists'' AS status'
);

PREPARE create_index_statement FROM @create_index_sql;
EXECUTE create_index_statement;
DEALLOCATE PREPARE create_index_statement;

SET @drop_index_sql = IF(
    (
        SELECT COUNT(*)
        FROM information_schema.statistics
        WHERE table_schema = DATABASE()
          AND table_name = 'registrations'
          AND index_name = 'student_id'
          AND non_unique = 0
    ) > 0,
    'ALTER TABLE registrations DROP INDEX student_id',
    'SELECT ''Unique index already removed'' AS status'
);

PREPARE drop_index_statement FROM @drop_index_sql;
EXECUTE drop_index_statement;
DEALLOCATE PREPARE drop_index_statement;

-- ==================================================
-- TASK 1: SELF JOIN - STUDENT REFERRALS
-- ==================================================

SELECT
    s.student_name AS student,
    ref.student_name AS referred_by_name
FROM students s
INNER JOIN students ref
    ON s.referred_by = ref.student_id
WHERE s.referred_by IS NOT NULL;

SELECT
    (
        SELECT COUNT(*)
        FROM students
        WHERE referred_by IS NOT NULL
    ) AS non_null_referred_by_count,

    (
        SELECT COUNT(*)
        FROM students s
        INNER JOIN students ref
            ON s.referred_by = ref.student_id
        WHERE s.referred_by IS NOT NULL
    ) AS self_join_row_count;

-- ==================================================
-- TASK 2: MULTIPLE JOIN
-- ==================================================
SELECT
    r.reg_id,
    s.student_name,
    e.event_name,
    e.fee_inr,
    ref.student_name AS referred_by_name
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
LEFT JOIN students ref
    ON s.referred_by = ref.student_id
ORDER BY r.reg_id;


-- Check multiple JOIN row count.
SELECT COUNT(*) AS multiple_join_row_count
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
LEFT JOIN students ref
    ON s.referred_by = ref.student_id;

-- ==================================================
-- TASK 3: INSERT FIVE DUPLICATE REGISTRATIONS
-- ==================================================
DROP TEMPORARY TABLE IF EXISTS fest_duplicate_source;
CREATE TEMPORARY TABLE fest_duplicate_source AS
SELECT
    reg_id,
    student_id,
    event_id,
    reg_date
FROM registrations
WHERE reg_id BETWEEN 1 AND 5;

INSERT INTO registrations (
    reg_id,
    student_id,
    event_id,
    reg_date
)
SELECT
    200 + reg_id,
    student_id,
    event_id,
    reg_date
FROM fest_duplicate_source
ORDER BY reg_id;

DROP TEMPORARY TABLE IF EXISTS fest_duplicate_source;

-- Check total registrations.
SELECT COUNT(*) AS total_registrations
FROM registrations;

-- ==================================================
-- TASK 3: FIND DUPLICATE REGISTRATION PAIRS
-- ==================================================
SELECT
    s.student_name,
    e.event_name,
    COUNT(*) AS registration_count
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
GROUP BY
    r.student_id,
    r.event_id,
    s.student_name,
    e.event_name
HAVING COUNT(*) > 1
ORDER BY
    s.student_name,
    e.event_name;

-- ==================================================
-- TASK 4: FULL JOIN USING LEFT JOIN AND RIGHT JOIN
-- ==================================================

SELECT
    s.student_id,
    s.student_name,
    r.reg_id,
    r.event_id
FROM students s
LEFT JOIN registrations r
    ON s.student_id = r.student_id

UNION

SELECT
    s.student_id,
    s.student_name,
    r.reg_id,
    r.event_id
FROM students s
RIGHT JOIN registrations r
    ON s.student_id = r.student_id
WHERE s.student_id IS NULL;


SELECT COUNT(*) AS full_join_row_count
FROM (
    SELECT
        s.student_id,
        s.student_name,
        r.reg_id,
        r.event_id
    FROM students s
    LEFT JOIN registrations r
        ON s.student_id = r.student_id

    UNION

    SELECT
        s.student_id,
        s.student_name,
        r.reg_id,
        r.event_id
    FROM students s
    RIGHT JOIN registrations r
        ON s.student_id = r.student_id
    WHERE s.student_id IS NULL
) AS full_join_result;
