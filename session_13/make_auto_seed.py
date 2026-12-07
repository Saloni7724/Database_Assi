import random
from datetime import date, timedelta

# Keep the generated data consistent
random.seed(42)

# ----------------------------------
# STEP 1: CREATE 30 DRIVERS
# ----------------------------------

cities = (
    ["Ahmedabad"] * 8
    + ["Surat"] * 8
    + ["Vadodara"] * 7
    + ["Rajkot"] * 7
)

# Shuffle city assignments while preserving the required split
random.shuffle(cities)

drivers = []

for driver_id in range(1, 31):
    driver_name = f"Driver_{driver_id:02d}"
    city = cities[driver_id - 1]

    drivers.append((driver_id, driver_name, city))


# ----------------------------------
# STEP 2: CREATE 900 TRIPS
# ----------------------------------

trips = []

start_date = date(2026, 1, 1)

for trip_id in range(1, 901):

    driver_id = random.randint(1, 30)

    distance_km = random.randint(1, 25)

    fare_inr = 30 + 14 * distance_km

    trip_date = start_date + timedelta(
        days=(trip_id - 1) % 90
    )

    trips.append((
        trip_id,
        driver_id,
        trip_date.isoformat(),
        distance_km,
        fare_inr
    ))


# ----------------------------------
# STEP 3: HELPER FUNCTION FOR SQL
# ----------------------------------

def sql_value(value):
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    return str(value)


def insert_statement(table_name, columns, rows):
    column_names = ", ".join(columns)

    values = []

    for row in rows:
        row_values = ", ".join(sql_value(value) for value in row)
        values.append(f"({row_values})")

    return (
        f"INSERT INTO {table_name} ({column_names}) VALUES\n"
        + ",\n".join(values)
        + ";\n"
    )


# ----------------------------------
# STEP 4: GENERATE auto_seed.sql
# ----------------------------------

sql_content = """
CREATE DATABASE IF NOT EXISTS auto_db;
USE auto_db;

DROP TABLE IF EXISTS trips;
DROP TABLE IF EXISTS drivers;

CREATE TABLE drivers (
    driver_id INT PRIMARY KEY,
    driver_name VARCHAR(30) NOT NULL,
    city VARCHAR(30) NOT NULL
);

CREATE TABLE trips (
    trip_id INT PRIMARY KEY,
    driver_id INT NOT NULL,
    trip_date DATE NOT NULL,
    distance_km INT NOT NULL,
    fare_inr INT NOT NULL,
    FOREIGN KEY (driver_id) REFERENCES drivers(driver_id)
);

"""

sql_content += insert_statement(
    "drivers",
    ["driver_id", "driver_name", "city"],
    drivers
)

sql_content += insert_statement(
    "trips",
    ["trip_id", "driver_id", "trip_date", "distance_km", "fare_inr"],
    trips
)

with open("auto_seed.sql", "w", encoding="utf-8") as file:
    file.write(sql_content)


# ----------------------------------
# STEP 5: DISPLAY SUMMARY
# ----------------------------------

print("auto_seed.sql created successfully!")

print("Total drivers:", len(drivers))
print("Total trips:", len(trips))

print("\nCity-wise driver count:")

for city in ["Ahmedabad", "Surat", "Vadodara", "Rajkot"]:
    count = sum(1 for driver in drivers if driver[2] == city)
    print(city, ":", count)

print("\nTrip dates:")
print("First date:", min(trip[2] for trip in trips))
print("Last date:", max(trip[2] for trip in trips))

print("\nFare calculation: 30 + 14 * distance_km")
