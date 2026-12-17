
# CodeAlpha Internship - Task 3
# Data Visualization using Python

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Set folder paths
BASE_DIR = Path(__file__).resolve().parent

dataset_path = (
    BASE_DIR.parent / "Task_2_EDA" / "Sample - Superstore.csv"
)

chart_folder = BASE_DIR / "charts"
chart_folder.mkdir(exist_ok=True)

# Read the dataset
data = pd.read_csv(dataset_path, encoding="latin1")

print("Dataset loaded successfully!")
print("Dataset Shape:", data.shape)

# Convert Order Date into datetime
data["Order Date"] = pd.to_datetime(
    data["Order Date"],
    errors="coerce"
)

# Graph 1: Sales by Category
sales = data.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
sales.sort_values(ascending=False).plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(chart_folder / "sales_by_category.png")
plt.close()

# Graph 2: Profit by Region
profit = data.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8, 5))
profit.sort_values(ascending=False).plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(chart_folder / "profit_by_region.png")
plt.close()

# Graph 3: Monthly Sales Trend
monthly_sales = data.groupby(
    data["Order Date"].dt.to_period("M")
)["Sales"].sum()

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend (2014-2017)")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(chart_folder / "monthly_sales.png")
plt.close()

# Graph 4: Profit by Sub-Category
sub_profit = data.groupby("Sub-Category")["Profit"].sum()

plt.figure(figsize=(11, 6))
sub_profit.sort_values().plot(kind="bar")

plt.title("Profit by Sub-Category")
plt.xlabel("Sub-Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(chart_folder / "profit_by_subcategory.png")
plt.close()

# Graph 5: Sales Distribution by Segment
segment = data.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(7, 7))
plt.pie(
    segment,
    labels=segment.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title("Sales Distribution by Segment")
plt.tight_layout()
plt.savefig(chart_folder / "sales_by_segment.png")
plt.close()

# Graph 6: Sales vs Profit
plt.figure(figsize=(8, 5))

plt.scatter(
    data["Sales"],
    data["Profit"],
    alpha=0.4
)

plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(chart_folder / "sales_vs_profit.png")
plt.close()

print("\nAll 6 graphs created successfully!")
print("Charts saved in:", chart_folder)
