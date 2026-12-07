-- TASK 2

SELECT
    d.dept_name,
    COUNT(e.emp_id) AS headcount,
    ROUND(AVG(e.monthly_salary_inr), 0) AS avg_salary_inr,
    MIN(e.monthly_salary_inr) AS min_salary_inr,
    MAX(e.monthly_salary_inr) AS max_salary_inr,
    SUM(e.monthly_salary_inr) AS total_salary_bill_inr
FROM departments d
JOIN employees e
    ON d.dept_id = e.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY total_salary_bill_inr DESC;
 
-- TASK 3

WITH employee_salary_ranks AS (
    SELECT
        d.dept_name,
        e.dept_id,
        e.emp_name,
        e.designation,
        e.monthly_salary_inr,
        DENSE_RANK() OVER (
            PARTITION BY e.dept_id
            ORDER BY e.monthly_salary_inr DESC
        ) AS salary_rank
    FROM employees e
    JOIN departments d
        ON e.dept_id = d.dept_id
)

SELECT
    dept_name,
    emp_name,
    designation,
    monthly_salary_inr,
    salary_rank
FROM employee_salary_ranks
WHERE salary_rank BETWEEN 1 AND 3
ORDER BY dept_name, salary_rank, emp_name;


-- TASK 4

WITH department_salary AS (
    SELECT
        e.emp_id,
        e.emp_name,
        e.dept_id,
        e.monthly_salary_inr AS salary,
        AVG(e.monthly_salary_inr) OVER (
            PARTITION BY e.dept_id
        ) AS dept_avg
    FROM employees e
)

SELECT
    ds.emp_name,
    d.dept_name,
    ds.salary,
    ROUND(ds.dept_avg, 2) AS dept_avg,
    pr.rating
FROM department_salary ds
JOIN departments d
    ON ds.dept_id = d.dept_id
JOIN performance_reviews pr
    ON ds.emp_id = pr.emp_id
WHERE pr.review_year = 2025
  AND pr.rating <= 2
  AND ds.salary > 1.3 * ds.dept_avg
ORDER BY ds.salary DESC;
