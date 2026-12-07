
import runpy
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned DataFrame from Task 2
result = runpy.run_path(r"E:\DB_Assi\M4_A1_Assignment\task2_data_cleaning.py")
df = result["df"]

# Set a clean chart style
sns.set_style("whitegrid")

# Create a dashboard with 4 charts
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# --------------------------------------------------
# CHART 1: Number of orders per category
# --------------------------------------------------
sns.countplot(
    data=df,
    x="category",
    ax=axes[0, 0]
)

axes[0, 0].set_title("Number of Orders per Category")
axes[0, 0].set_xlabel("Food Category")
axes[0, 0].set_ylabel("Number of Orders")
axes[0, 0].tick_params(axis="x", rotation=20)

# --------------------------------------------------
# CHART 2: Delivery time by category
# --------------------------------------------------
sns.boxplot(
    data=df,
    x="category",
    y="delivery_time_mins",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Delivery Time by Food Category")
axes[0, 1].set_xlabel("Food Category")
axes[0, 1].set_ylabel("Delivery Time (Minutes)")
axes[0, 1].tick_params(axis="x", rotation=20)

# --------------------------------------------------
# CHART 3: Average order value per restaurant
# --------------------------------------------------
average_order_value = (
    df.groupby("restaurant_name")["order_value"]
    .mean()
    .sort_values()
)

axes[1, 0].barh(
    average_order_value.index,
    average_order_value.values
)

axes[1, 0].set_title("Average Order Value per Restaurant")
axes[1, 0].set_xlabel("Average Order Value (INR)")
axes[1, 0].set_ylabel("Restaurant")

# --------------------------------------------------
# CHART 4: Correlation heatmap
# --------------------------------------------------
numeric_df = df.select_dtypes(include="number")
correlation_matrix = numeric_df.corr()

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=axes[1, 1]
)

axes[1, 1].set_title("Correlation Heatmap")

# Adjust spacing between charts
plt.tight_layout()

# Save dashboard image
plt.savefig(
    "food_delivery_dashboard.png",
    dpi=150,
    bbox_inches="tight"
)

print("Dashboard saved successfully as food_delivery_dashboard.png")

# Display all four charts
plt.show()
