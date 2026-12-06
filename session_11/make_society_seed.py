import random
from datetime import date

# Required random seed
random.seed(42)

# =====================================
# 1. CREATE 50 FLATS
# =====================================

flats = []

for flat_id in range(1, 51):
    tower = random.choice(["A", "B", "C", "D"])
    bhk = random.randint(1, 3)

    flats.append((flat_id, tower, bhk))


# =====================================
# 2. CREATE 600 METER READINGS
# One reading per flat per month in 2025
# =====================================

meter_readings = []
reading_id = 1

for flat_id, tower, bhk in flats:
    for month in range(1, 13):

        # Bigger BHK flats generally use more electricity
        if bhk == 1:
            units_kwh = random.randint(40, 250)
        elif bhk == 2:
            units_kwh = random.randint(100, 420)
        else:
            units_kwh = random.randint(180, 600)

        # Bill is units multiplied by 7.5
        bill_inr = round(units_kwh * 7.5, 2)

        reading_month = date(2025, month, 1).isoformat()

        meter_readings.append(
            (reading_id, flat_id, reading_month, units_kwh, bill_inr)
        )

        reading_id += 1


# =====================================
# 3. HELPER FUNCTION FOR SQL VALUES
# =====================================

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


# =====================================
# 4. CREATE society_seed.sql
# =====================================

sql = """-- Housing Society Database Seed File
-- Database: society_db

CREATE DATABASE IF NOT EXISTS society_db;
USE society_db;

DROP TABLE IF EXISTS meter_readings;
DROP TABLE IF EXISTS flats;

-- Flats table
CREATE TABLE flats (
    flat_id INT PRIMARY KEY,
    tower CHAR(1) NOT NULL,
    bhk INT NOT NULL
);

-- Meter readings table
CREATE TABLE meter_readings (
    reading_id INT PRIMARY KEY,
    flat_id INT NOT NULL,
    reading_month DATE NOT NULL,
    units_kwh INT NOT NULL,
    bill_inr DECIMAL(10,2) NOT NULL,
    UNIQUE (flat_id, reading_month),
    FOREIGN KEY (flat_id) REFERENCES flats(flat_id)
);

"""

sql += insert_statement(
    "flats",
    ["flat_id", "tower", "bhk"],
    flats
)

sql += insert_statement(
    "meter_readings",
    ["reading_id", "flat_id", "reading_month", "units_kwh", "bill_inr"],
    meter_readings
)

with open("society_seed.sql", "w", encoding="utf-8") as file:
    file.write(sql)


# =====================================
# 5. DISPLAY GENERATION SUMMARY
# =====================================

print("society_seed.sql created successfully!")
print("Total flats:", len(flats))
print("Total meter readings:", len(meter_readings))
print("Months covered: January to December 2025")
print("Electricity rate: Rs. 7.50 per unit")
print("Bill calculation: units_kwh * 7.5")