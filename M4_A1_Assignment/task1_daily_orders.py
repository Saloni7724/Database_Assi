
# ==================================================
# M4-A1 ASSESSMENT
# SECTION B - TASK 1
# DAILY ORDER ANALYSIS WITH NUMPY
# ==================================================

import numpy as np

# --------------------------------------------------
# STEP 1: GENERATE DATA FOR 30 DAYS
# --------------------------------------------------

np.random.seed(42)

# Generate daily order counts between 100 and 800
order_counts = np.random.randint(100, 801, size=30)

# Generate daily revenue between 5000 and 50000
daily_revenue = np.random.uniform(5000, 50000, size=30)


# --------------------------------------------------
# STEP 2: CALCULATE TOTAL ORDERS AND TOTAL REVENUE
# --------------------------------------------------

total_orders = np.sum(order_counts)

total_revenue = np.sum(daily_revenue)

print("=" * 55)
print("FOOD DELIVERY - DAILY ORDER ANALYSIS")
print("=" * 55)

print("\nDAILY DATA")
print("-" * 55)

print("Daily order counts:")
print(order_counts)

print("\nDaily revenue:")
print(np.round(daily_revenue, 2))


# --------------------------------------------------
# STEP 3: CALCULATE MEAN AND STANDARD DEVIATION
# --------------------------------------------------

mean_orders = np.mean(order_counts)

std_orders = np.std(order_counts)

print("\nORDER STATISTICS")
print("-" * 55)

print("Total orders:", total_orders)
print("Total revenue: Rs.", round(total_revenue, 2))
print("Mean daily orders:", round(mean_orders, 2))
print("Standard deviation:", round(std_orders, 2))


# --------------------------------------------------
# STEP 4: FIND THE DAY WITH HIGHEST REVENUE
# --------------------------------------------------

highest_revenue_index = np.argmax(daily_revenue)

highest_revenue_day = highest_revenue_index + 1

highest_revenue = daily_revenue[highest_revenue_index]

print("\nHIGHEST REVENUE DAY")
print("-" * 55)

print("Day number:", highest_revenue_day)
print("Highest revenue: Rs.", round(highest_revenue, 2))


# --------------------------------------------------
# STEP 5: IDENTIFY SURGE DAYS USING BOOLEAN INDEXING
# --------------------------------------------------

surge_threshold = mean_orders + std_orders

# Create Boolean mask
surge_mask = order_counts > surge_threshold

# Select surge-day orders and revenue
surge_orders = order_counts[surge_mask]

surge_revenue = daily_revenue[surge_mask]

# Find the number of surge days
number_of_surge_days = np.sum(surge_mask)

# Calculate total revenue on surge days
total_surge_revenue = np.sum(surge_revenue)

print("\nSURGE DAY ANALYSIS")
print("-" * 55)

print("Surge threshold:", round(surge_threshold, 2))
print("Number of surge days:", number_of_surge_days)
print("Surge-day orders:", surge_orders)
print("Total surge-day revenue: Rs.",
      round(total_surge_revenue, 2))


# --------------------------------------------------
# STEP 6: RESHAPE ORDERS INTO A 5 x 6 MATRIX
# --------------------------------------------------

weekly_orders = order_counts.reshape(5, 6)

# Calculate total orders for each weekly block
weekly_totals = np.sum(weekly_orders, axis=1)

print("\nWEEKLY ORDER ANALYSIS")
print("-" * 55)

print("5 x 6 Order Matrix:")
print(weekly_orders)

print("\nTotal orders for each weekly block:")

for week_number, total in enumerate(weekly_totals, start=1):
    print(f"Week {week_number}: {total} orders")


# --------------------------------------------------
# STEP 7: FINAL SUMMARY
# --------------------------------------------------

print("\n" + "=" * 55)
print("TASK 1 COMPLETED SUCCESSFULLY")
print("=" * 55)
