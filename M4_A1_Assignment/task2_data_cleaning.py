
# ==================================================
# M4-A1 ASSESSMENT
# SECTION B - TASK 2
# FOOD DELIVERY ORDERS DATA CLEANING PIPELINE
# ==================================================

import pandas as pd

# --------------------------------------------------
# STEP 1: CREATE A DATAFRAME WITH 20 ROWS
# --------------------------------------------------

data = {
    "order_id": range(1, 21),

    "customer_name": [
        "Aarav", "Priya", "Rahul", "Neha", "Amit",
        "Sneha", "Rohan", "Kavya", "Arjun", "Pooja",
        "Vikram", "Ananya", "Karan", "Meera", "Raj",
        "Isha", "Dev", "Riya", "Manish", "Simran"
    ],

    "restaurant_name": [
        "Food Hub", "Spice House", "Pizza Corner", "Food Hub",
        "Burger Point", "Spice House", "Pizza Corner", "Food Hub",
        "Burger Point", "Spice House", "Food Hub", "Pizza Corner",
        "Burger Point", "Spice House", "Food Hub", "Pizza Corner",
        "Burger Point", "Spice House", "Food Hub", "Pizza Corner"
    ],

    "category": [
        "Indian", "Chinese", "Italian", "Indian", "Fast Food",
        "Chinese", "Italian", "Indian", "Fast Food", "Chinese",
        "Indian", "Italian", "Fast Food", "Chinese", "Indian",
        "Italian", "Fast Food", "Chinese", "Indian", "Italian"
    ],

    "delivery_time_mins": [
        30, 35, 25, 40, 28, 32, 45, 38, 27, 33,
        29, 42, 31, 36, 26, 39, 34, 28, 41, 30
    ],

    "order_value": [
        200, 250, 300, 350, 400, 450, 500, 550, 600, 650,
        700, 750, 320, 380, 420, 480, 280, 220, 2500, 3000
    ],

    "rating": [
        4.5, 4.0, 4.2, 4.8, 3.9, 4.3, 4.1, 4.6, 3.8, 4.4,
        4.7, 4.2, 4.0, 4.5, 4.3, 4.1, 3.9, 4.6, 4.8, 4.2
    ]
}

df = pd.DataFrame(data)

print("=" * 60)
print("FOOD DELIVERY DATA CLEANING PIPELINE")
print("=" * 60)

print("\nORIGINAL DATAFRAME")
print("-" * 60)
print(df)


# --------------------------------------------------
# STEP 2: INTRODUCE MISSING VALUES
# --------------------------------------------------

df.loc[2, "delivery_time_mins"] = None
df.loc[7, "delivery_time_mins"] = None

df.loc[4, "order_value"] = None

df.loc[8, "rating"] = None

df.loc[9, "category"] = None

print("\nNULL COUNTS BEFORE CLEANING")
print("-" * 60)
print(df.isnull().sum())


# --------------------------------------------------
# STEP 3: INTRODUCE 3 DUPLICATE ROWS
# --------------------------------------------------

duplicate_rows = df.iloc[[0, 1, 2]]

df = pd.concat(
    [df, duplicate_rows],
    ignore_index=True
)

print("\nDATAFRAME BEFORE CLEANING")
print("-" * 60)
print("Shape before cleaning:", df.shape)


# --------------------------------------------------
# STEP 4: FILL MISSING VALUES
# --------------------------------------------------

# Fill delivery time with its median
df["delivery_time_mins"] = df["delivery_time_mins"].fillna(
    df["delivery_time_mins"].median()
)

# Fill order value with its median
df["order_value"] = df["order_value"].fillna(
    df["order_value"].median()
)

# Fill rating with its mean rounded to 1 decimal
rating_mean = round(df["rating"].mean(), 1)

df["rating"] = df["rating"].fillna(rating_mean)

# Fill category with its mode
category_mode = df["category"].mode()[0]

df["category"] = df["category"].fillna(category_mode)


# --------------------------------------------------
# STEP 5: PRINT NULL COUNTS AFTER FILLING
# --------------------------------------------------

print("\nNULL COUNTS AFTER CLEANING MISSING VALUES")
print("-" * 60)
print(df.isnull().sum())


# --------------------------------------------------
# STEP 6: REMOVE DUPLICATE ROWS
# --------------------------------------------------

print("\nDUPLICATE ROW REMOVAL")
print("-" * 60)

print("Shape before removing duplicates:", df.shape)

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)


# --------------------------------------------------
# STEP 7: DETECT OUTLIERS USING IQR METHOD
# --------------------------------------------------

Q1 = df["order_value"].quantile(0.25)

Q3 = df["order_value"].quantile(0.75)

IQR = Q3 - Q1

lower_fence = Q1 - (1.5 * IQR)

upper_fence = Q3 + (1.5 * IQR)

print("\nOUTLIER ANALYSIS")
print("-" * 60)

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower fence:", lower_fence)
print("Upper fence:", upper_fence)

# Find rows outside the IQR fences
outliers = df[
    (df["order_value"] < lower_fence) |
    (df["order_value"] > upper_fence)
]

print("\nOUTLIER ROWS")
print("-" * 60)
print(outliers)


# --------------------------------------------------
# STEP 8: CAP OUTLIERS USING CLIP()
# --------------------------------------------------

df["order_value"] = df["order_value"].clip(
    upper=upper_fence
)

print("\nDATAFRAME AFTER CAPPING OUTLIERS")
print("-" * 60)
print(df)


# --------------------------------------------------
# STEP 9: FINAL DATA QUALITY SUMMARY
# --------------------------------------------------

print("\nFINAL DATA QUALITY SUMMARY")
print("-" * 60)

print("Final number of rows:", len(df))
print("Final number of columns:", len(df.columns))
print("Remaining missing values:", df.isnull().sum().sum())
print("Remaining duplicate rows:", df.duplicated().sum())

print("\n" + "=" * 60)
print("TASK 2 COMPLETED SUCCESSFULLY")
print("=" * 60)
