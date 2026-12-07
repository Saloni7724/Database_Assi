
import random
from datetime import date, timedelta

# ==========================================
# GYM DATABASE SEED GENERATOR
# ==========================================

random.seed(42)

# ==========================================
# 1. PLANS - EXACTLY 4 ROWS
# ==========================================

plans = [
    (1, "Basic Monthly", 800),
    (2, "Standard Quarterly", 2100),
    (3, "Premium Half Yearly", 3900),
    (4, "Elite Annual", 7000)
]

# ==========================================
# 2. MEMBERS - EXACTLY 300 ROWS
# ==========================================

members = []

start_date = date(2025, 1, 1)
end_date = date(2026, 12, 31)
date_range = (end_date - start_date).days

shared_emails = {
    1: "shared01@gmail.com",
    2: "shared01@gmail.com",
    3: "shared02@gmail.com",
    4: "shared02@gmail.com",
    5: "shared03@gmail.com",
    6: "shared03@gmail.com",
    7: "shared04@gmail.com",
    8: "shared04@gmail.com",
    9: "shared05@gmail.com",
    10: "shared05@gmail.com"
}

for member_id in range(1, 301):

    member_name = f"Member_{member_id:03d}"
    plan_id = random.randint(1, 4)

    if member_id in shared_emails:
        email = shared_emails[member_id]
    else:
        email = f"member{member_id:03d}@gmail.com"

    joined_on = start_date + timedelta(
        days=random.randint(0, date_range)
    )

    members.append((
        member_id,
        member_name,
        plan_id,
        email,
        joined_on
    ))

# ==========================================
# 3. VISITS - EXACTLY 20,000 ROWS
# ==========================================

visits = []

for visit_id in range(1, 20001):

    # Only members 1 to 260 can visit.
    member_id = random.randint(1, 260)

    visit_date = start_date + timedelta(
        days=random.randint(0, date_range)
    )

    visits.append((
        visit_id,
        member_id,
        visit_date
    ))

# ==========================================
# 4. FUNCTION TO GENERATE BATCH INSERTS
# ==========================================

def create_insert(table_name, columns, rows, batch_size=1000):

    statements = []
    column_names = ", ".join(columns)

    for start in range(0, len(rows), batch_size):

        batch = rows[start:start + batch_size]
        values = []

        for row in batch:

            formatted_values = []

            for value in row:

                if isinstance(value, str):
                    formatted_value = (
                        "'" + value.replace("'", "''") + "'"
                    )

                elif isinstance(value, date):
                    formatted_value = f"'{value.isoformat()}'"

                else:
                    formatted_value = str(value)

                formatted_values.append(formatted_value)

            values.append(
                "(" + ", ".join(formatted_values) + ")"
            )

        statement = (
            f"INSERT INTO {table_name} ({column_names}) VALUES\n"
            + ",\n".join(values)
            + ";"
        )

        statements.append(statement)

    return "\n\n".join(statements)


# ==========================================
# 5. CREATE SQL FILE
# ==========================================

sql = []

sql.append("-- GYM DATABASE SEED FILE")
sql.append("CREATE DATABASE IF NOT EXISTS gym_db;")
sql.append("USE gym_db;")

sql.append("""
SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS visits;
DROP TABLE IF EXISTS members;
DROP TABLE IF EXISTS plans;

SET FOREIGN_KEY_CHECKS = 1;
""")

# ==========================================
# 6. CREATE TABLES
# ==========================================

sql.append("""
CREATE TABLE plans (
    plan_id INT PRIMARY KEY,
    plan_name VARCHAR(100) NOT NULL,
    fee_inr INT NOT NULL
);
""")

sql.append("""
CREATE TABLE members (
    member_id INT PRIMARY KEY,
    member_name VARCHAR(100) NOT NULL,
    plan_id INT NOT NULL,
    email VARCHAR(150) NOT NULL,
    joined_on DATE NOT NULL,
    FOREIGN KEY (plan_id) REFERENCES plans(plan_id)
);
""")

# No foreign key on visits.member_id.
# This allows EXPLAIN comparison before and after
# creating the requested member_id index.

sql.append("""
CREATE TABLE visits (
    visit_id INT PRIMARY KEY,
    member_id INT NOT NULL,
    visit_date DATE NOT NULL
);
""")

# ==========================================
# 7. INSERT PLANS
# ==========================================

sql.append("-- INSERT PLANS")

sql.append(
    create_insert(
        "plans",
        ["plan_id", "plan_name", "fee_inr"],
        plans
    )
)

# ==========================================
# 8. INSERT MEMBERS
# ==========================================

sql.append("-- INSERT MEMBERS")

sql.append(
    create_insert(
        "members",
        [
            "member_id",
            "member_name",
            "plan_id",
            "email",
            "joined_on"
        ],
        members
    )
)

# ==========================================
# 9. INSERT VISITS IN BATCHES OF 1000
# ==========================================

sql.append("-- INSERT VISITS IN BATCHES OF 1000")

sql.append(
    create_insert(
        "visits",
        ["visit_id", "member_id", "visit_date"],
        visits,
        batch_size=1000
    )
)

# ==========================================
# 10. SAVE SQL FILE
# ==========================================

with open("gym_seed.sql", "w", encoding="utf-8") as file:
    file.write("\n\n".join(sql))

# ==========================================
# 11. VERIFY DATA
# ==========================================

email_counts = {}

for member in members:
    email = member[3]
    email_counts[email] = email_counts.get(email, 0) + 1

shared_email_groups = sum(
    1 for count in email_counts.values() if count > 1
)

never_visit_members = [
    member[0] for member in members if member[0] >= 261
]

visited_member_ids = {visit[1] for visit in visits}

unexpected_visits = [
    member_id for member_id in visited_member_ids
    if member_id >= 261
]

visit_batches = (len(visits) + 999) // 1000

# ==========================================
# 12. VALIDATION
# ==========================================

assert len(plans) == 4
assert len(members) == 300
assert len(visits) == 20000
assert shared_email_groups == 5
assert all(email_counts[email] == 2
           for email in email_counts if email.startswith("shared"))
assert len(never_visit_members) == 40
assert len(unexpected_visits) == 0
assert visit_batches == 20

print("=" * 45)
print("GYM DATABASE SQL FILE CREATED")
print("=" * 45)
print("Plans:", len(plans))
print("Members:", len(members))
print("Visits:", len(visits))
print("Visit INSERT batches:", visit_batches)
print("Shared email pairs:", shared_email_groups)
print("Members who never visit:", len(never_visit_members))
print("Unexpected visits by members 261-300:", len(unexpected_visits))
print("SQL file: gym_seed.sql")
print("=" * 45)
print("ALL DATA CHECKS PASSED SUCCESSFULLY!")
print("=" * 45)
