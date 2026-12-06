
import random
from datetime import date

# Use the required random seed
random.seed(42)

# 12 first names
first_names = [
    "Aarav", "Vivaan", "Aditya", "Vihaan",
    "Arjun", "Sai", "Reyansh", "Ayaan",
    "Krishna", "Ishaan", "Manav", "Mihir"
]

# 6 surnames (including Shah)
surnames = [
    "Patel", "Shah", "Desai",
    "Mehta", "Trivedi", "Joshi"
]

# 8 Ahmedabad areas
areas = [
    "Bopal", "Satellite", "Gota", "Naroda",
    "Maninagar", "Thaltej", "Vastrapur", "Chandkheda"
]

# Meal types
meal_types = ["Veg", "Jain", "Diet", "Regular"]

# Generate SQL file
with open("tiffin_seed.sql", "w", encoding="utf-8") as file:

    file.write("CREATE DATABASE IF NOT EXISTS tiffin_db;\n")
    file.write("USE tiffin_db;\n\n")

    file.write("DROP TABLE IF EXISTS tiffin_orders;\n\n")

    # Create table
    file.write("""
CREATE TABLE tiffin_orders (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    area VARCHAR(50),
    meal_type VARCHAR(20),
    quantity INT,
    price_inr DECIMAL(8,2),
    order_date DATE,
    delivery_minutes INT,
    rating INT
);

""")

    # Insert 300 orders
    file.write("""
INSERT INTO tiffin_orders
(order_id, customer_name, area, meal_type, quantity,
 price_inr, order_date, delivery_minutes, rating)
VALUES
""")

    records = []

    for order_id in range(1, 301):

        first_name = random.choice(first_names)
        surname = random.choice(surnames)
        customer_name = first_name + " " + surname

        area = random.choice(areas)
        meal_type = random.choice(meal_types)

        quantity = random.randint(1, 5)
        price_inr = random.randint(60, 250)

        month = random.randint(1, 3)
        day = random.randint(1, 28)
        order_date = date(2026, month, day)

        delivery_minutes = random.randint(15, 70)
        rating = random.randint(1, 5)

        record = (
            f"({order_id}, '{customer_name}', '{area}', "
            f"'{meal_type}', {quantity}, {price_inr}, "
            f"'{order_date}', {delivery_minutes}, {rating})"
        )

        records.append(record)

    file.write(",\n".join(records))
    file.write(";\n")

print("tiffin_seed.sql created successfully!")
print("Total orders generated: 300")
