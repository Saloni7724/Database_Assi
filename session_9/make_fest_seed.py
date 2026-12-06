import random
from datetime import date, timedelta

# Required random seed
random.seed(42)

# -----------------------------
# 1. CREATE STUDENTS (60 ROWS)
# -----------------------------

branches = ["Computer", "IT", "Mechanical", "Civil", "Electrical"]
students = []

# Select exactly 25 students (from ID 2 to 60) to have a referral
referred_students = set(random.sample(range(2, 61), 25))

for student_id in range(1, 61):
    student_name = f"Student_{student_id:02d}"
    branch = random.choice(branches)
    year = random.randint(1, 4)

    if student_id in referred_students:
        referred_by = random.randint(1, student_id - 1)
    else:
        referred_by = None

    students.append(
        (student_id, student_name, branch, year, referred_by)
    )


# -----------------------------
# 2. CREATE EVENTS (8 ROWS)
# -----------------------------

event_names = [
    "Coding Competition",
    "Dance Battle",
    "Singing Competition",
    "Photography Contest",
    "Quiz Competition",
    "Drama Night",
    "Art Exhibition",
    "Treasure Hunt"
]

halls = [
    "Main Hall",
    "Auditorium",
    "Seminar Hall",
    "Open Ground"
]

events = []

for event_id in range(1, 9):
    event_name = event_names[event_id - 1]
    fee_inr = random.choice([0, 50, 100, 150, 200, 250, 300])
    hall = random.choice(halls)

    events.append((event_id, event_name, fee_inr, hall))


# -----------------------------
# 3. CREATE REGISTRATIONS (200 ROWS)
# -----------------------------

# Students 1 to 50 and events 1 to 6 only
# Each student-event pair must be unique
all_pairs = [
    (student_id, event_id)
    for student_id in range(1, 51)
    for event_id in range(1, 7)
]

selected_pairs = random.sample(all_pairs, 200)

start_date = date(2026, 1, 1)
registrations = []

for reg_id, (student_id, event_id) in enumerate(selected_pairs, start=1):
    random_days = random.randint(0, 89)
    reg_date = start_date + timedelta(days=random_days)

    registrations.append(
        (reg_id, student_id, event_id, reg_date.isoformat())
    )


# -----------------------------
# 4. HELPER TO FORMAT SQL VALUES
# -----------------------------

def sql_value(value):
    if value is None:
        return "NULL"

    if isinstance(value, str):
        value = value.replace("\\", "\\\\").replace("'", "''")
        return f"'{value}'"

    return str(value)


def insert_statement(table_name, columns, rows):
    column_text = ", ".join(columns)
    values_text = []

    for row in rows:
        values = ", ".join(sql_value(value) for value in row)
        values_text.append(f"({values})")

    return (
        f"INSERT INTO {table_name} ({column_text}) VALUES\n"
        + ",\n".join(values_text)
        + ";\n\n"
    )


# -----------------------------
# 5. CREATE fest_seed.sql
# -----------------------------

sql = """-- College Fest Database Seed File
-- Database: fest_db

CREATE DATABASE IF NOT EXISTS fest_db;
USE fest_db;

-- Drop tables in foreign-key dependency order
DROP TABLE IF EXISTS registrations;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS students;

-- Students table
CREATE TABLE students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    branch VARCHAR(30) NOT NULL,
    year INT NOT NULL,
    referred_by INT NULL,
    FOREIGN KEY (referred_by) REFERENCES students(student_id)
);

-- Events table
CREATE TABLE events (
    event_id INT PRIMARY KEY,
    event_name VARCHAR(100) NOT NULL,
    fee_inr DECIMAL(8,2) NOT NULL,
    hall VARCHAR(50) NOT NULL
);

-- Registrations table
CREATE TABLE registrations (
    reg_id INT PRIMARY KEY,
    student_id INT NOT NULL,
    event_id INT NOT NULL,
    reg_date DATE NOT NULL,
    UNIQUE (student_id, event_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (event_id) REFERENCES events(event_id)
);

"""

sql += insert_statement(
    "students",
    ["student_id", "student_name", "branch", "year", "referred_by"],
    students
)

sql += insert_statement(
    "events",
    ["event_id", "event_name", "fee_inr", "hall"],
    events
)

sql += insert_statement(
    "registrations",
    ["reg_id", "student_id", "event_id", "reg_date"],
    registrations
)

with open("fest_seed.sql", "w", encoding="utf-8") as file:
    file.write(sql)

print("fest_seed.sql created successfully!")
print("Students:", len(students))
print("Events:", len(events))
print("Registrations:", len(registrations))
print("Students with referrals:", len(referred_students))
print("Students without registrations: 51 to 60")
print("Events without registrations: 7 and 8")