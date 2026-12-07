import sqlite3
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# TASK 4: RESTAURANT PERFORMANCE REPORT
# --------------------------------------------------

# Save database and CSV in the same folder as this file
folder = Path(__file__).resolve().parent
db_path = folder / "food_delivery.db"
csv_path = folder / "restaurant_performance_report.csv"

print("=" * 60)
print("RESTAURANT PERFORMANCE REPORT")
print("=" * 60)

# --------------------------------------------------
# STEP 1: CONNECT TO SQLITE DATABASE
# --------------------------------------------------

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# --------------------------------------------------
# STEP 2: CREATE TABLES
# --------------------------------------------------

cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS restaurants")

cursor.execute("""
CREATE TABLE restaurants (
    restaurant_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    restaurant_id INTEGER,
    order_value REAL,
    delivery_time_mins REAL,
    rating REAL,
    FOREIGN KEY (restaurant_id)
        REFERENCES restaurants(restaurant_id)
)
""")

# --------------------------------------------------
# STEP 3: INSERT 8 RESTAURANTS
# --------------------------------------------------

restaurants = [
    (1, "Food Hub", "Indian", "Ahmedabad"),
    (2, "Spice House", "Chinese", "Ahmedabad"),
    (3, "Pizza Corner", "Italian", "Surat"),
    (4, "Burger Point", "Fast Food", "Ahmedabad"),
    (5, "Healthy Bites", "Healthy", "Vadodara"),
    (6, "Royal Thali", "Indian", "Surat"),
    (7, "Sweet Treats", "Desserts", "Vadodara"),
    (8, "Green Kitchen", "Healthy", "Ahmedabad")
]

cursor.executemany("""
INSERT INTO restaurants
(restaurant_id, name, category, city)
VALUES (?, ?, ?, ?)
""", restaurants)

# --------------------------------------------------
# STEP 4: INSERT 25 ORDERS
# --------------------------------------------------

orders = [
    (1, 1, 250, 30, 4.5),
    (2, 1, 300, 35, 4.6),
    (3, 1, 450, 28, 4.8),
    (4, 1, 200, 32, 4.3),

    (5, 2, 350, 40, 4.2),
    (6, 2, 400, 38, 4.4),
    (7, 2, 500, 35, 4.5),

    (8, 3, 600, 30, 4.7),
    (9, 3, 700, 32, 4.8),
    (10, 3, 550, 28, 4.6),
    (11, 3, 650, 35, 4.5),

    (12, 4, 180, 25, 4.0),
    (13, 4, 220, 30, 4.1),
    (14, 4, 250, 28, 3.9),

    (15, 5, 400, 35, 4.7),
    (16, 5, 450, 33, 4.8),
    (17, 5, 500, 38, 4.6),

    (18, 6, 550, 40, 4.4),
    (19, 6, 600, 42, 4.5),
    (20, 6, 650, 38, 4.6),

    (21, 7, 200, 25, 4.2),
    (22, 7, 250, 28, 4.3),
    (23, 7, 300, 30, 4.4),

    (24, 1, 350, 31, 4.7),
    (25, 3, 750, 29, 4.9)
]

cursor.executemany("""
INSERT INTO orders
(order_id, restaurant_id, order_value, delivery_time_mins, rating)
VALUES (?, ?, ?, ?, ?)
""", orders)

connection.commit()

print("\nDATABASE CREATED SUCCESSFULLY")
print("Total restaurants inserted:", len(restaurants))
print("Total orders inserted:", len(orders))

# --------------------------------------------------
# STEP 5: SQL PERFORMANCE ANALYSIS
# --------------------------------------------------

query = """
SELECT
    r.restaurant_id,
    r.name AS restaurant_name,
    r.category,
    r.city,
    COUNT(o.order_id) AS total_orders,
    ROUND(COALESCE(SUM(o.order_value), 0), 2) AS total_revenue,
    ROUND(AVG(o.rating), 2) AS avg_rating
FROM restaurants AS r
LEFT JOIN orders AS o
    ON r.restaurant_id = o.restaurant_id
GROUP BY
    r.restaurant_id,
    r.name,
    r.category,
    r.city
ORDER BY total_revenue DESC
"""

# Load SQL query result into Pandas DataFrame
df = pd.read_sql_query(query, connection)

# --------------------------------------------------
# STEP 6: CALCULATE REVENUE RANK
# --------------------------------------------------

df["revenue_rank"] = (
    df["total_revenue"]
    .rank(ascending=False, method="min")
    .astype(int)
)

# Sort by revenue rank
df = df.sort_values(
    by=["revenue_rank", "restaurant_name"]
).reset_index(drop=True)

print("\n" + "=" * 60)
print("COMPLETE RESTAURANT PERFORMANCE REPORT")
print("=" * 60)

print(df.to_string(index=False))

# --------------------------------------------------
# STEP 7: DISPLAY TOP 5 RESTAURANTS
# --------------------------------------------------

top_5 = df.head(5)

print("\n" + "=" * 60)
print("TOP 5 RESTAURANTS BY REVENUE")
print("=" * 60)

print(
    top_5[
        [
            "restaurant_name",
            "total_orders",
            "total_revenue",
            "avg_rating",
            "revenue_rank"
        ]
    ].to_string(index=False)
)

# --------------------------------------------------
# STEP 8: EXPORT COMPLETE REPORT TO CSV
# --------------------------------------------------

df.to_csv(csv_path, index=False)

print("\n" + "=" * 60)
print("TASK 4 COMPLETED SUCCESSFULLY")
print("=" * 60)

print("CSV report saved at:")
print(csv_path)

print("Database saved at:")
print(db_path)

# Close database connection
connection.close()