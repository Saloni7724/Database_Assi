
import random
from datetime import date, timedelta

# Set the random seed
random.seed(42)

# ----------------------------------
# 1. DEPARTMENTS
# ----------------------------------

departments = [
    (1, "Credit"),
    (2, "Risk and Compliance"),
    (3, "Finance"),
    (4, "Operations"),
    (5, "Human Resources")
]

# ----------------------------------
# 2. EMPLOYEES
# ----------------------------------

designations = {
    "Executive": (18000, 35000),
    "Senior Executive": (35000, 60000),
    "Manager": (60000, 100000),
    "Senior Manager": (100000, 150000)
}

employees = []

start_date = date(2019, 1, 1)
end_date = date(2025, 12, 31)
date_range = (end_date - start_date).days

emp_id = 1

for dept_id in range(1, 6):
    for i in range(24):

        designation = random.choice(list(designations.keys()))

        minimum, maximum = designations[designation]

        salary = random.randrange(
            minimum,
            maximum + 1,
            500
        )

        join_date = start_date + timedelta(
            days=random.randint(0, date_range)
        )

        emp_name = f"Emp_{emp_id:03d}"

        employees.append((
            emp_id,
            emp_name,
            dept_id,
            designation,
            salary,
            join_date
        ))

        emp_id += 1

# ----------------------------------
# 3. PERFORMANCE REVIEWS
# ----------------------------------

reviews = []

review_id = 1

for employee in employees:
    emp_id = employee[0]

    for year in [2024, 2025]:

        rating = random.randint(1, 5)

        reviews.append((
            review_id,
            emp_id,
            year,
            rating
        ))

        review_id += 1

# ----------------------------------
# 4. CREATE SQL FILE
# ----------------------------------

sql = []

sql.append("CREATE DATABASE IF NOT EXISTS nbfc_hr;")
sql.append("USE nbfc_hr;")
sql.append("")
sql.append("SET FOREIGN_KEY_CHECKS = 0;")
sql.append("DROP TABLE IF EXISTS performance_reviews;")
sql.append("DROP TABLE IF EXISTS employees;")
sql.append("DROP TABLE IF EXISTS departments;")
sql.append("SET FOREIGN_KEY_CHECKS = 1;")
sql.append("")

sql.append("""
CREATE TABLE departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL
);
""")

sql.append("""
CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50) NOT NULL,
    dept_id INT NOT NULL,
    designation VARCHAR(50) NOT NULL,
    monthly_salary_inr INT NOT NULL,
    join_date DATE NOT NULL,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
);
""")

sql.append("""
CREATE TABLE performance_reviews (
    review_id INT PRIMARY KEY,
    emp_id INT NOT NULL,
    review_year INT NOT NULL,
    rating INT NOT NULL,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
);
""")

sql.append("\nINSERT INTO departments (dept_id, dept_name) VALUES")

sql.append(
    ",\n".join(
        f"({dept_id}, '{dept_name}')"
        for dept_id, dept_name in departments
    ) + ";"
)

sql.append("\nINSERT INTO employees VALUES")

sql.append(
    ",\n".join(
        f"({emp_id}, '{emp_name}', {dept_id}, "
        f"'{designation}', {salary}, '{join_date}')"
        for emp_id, emp_name, dept_id, designation, salary, join_date
        in employees
    ) + ";"
)
sql.append("\nINSERT INTO performance_reviews VALUES")

sql.append(
    ",\n".join(
        f"({review_id}, {emp_id}, {year}, {rating})"
        for review_id, emp_id, year, rating in reviews
    ) + ";"
)

with open("hr_seed.sql", "w", encoding="utf-8") as file:
    file.write("\n".join(sql))

print("HR seed SQL file created successfully!")
print("Departments:", len(departments))
print("Employees:", len(employees))
print("Performance Reviews:", len(reviews))
print("SQL file: hr_seed.sql")
