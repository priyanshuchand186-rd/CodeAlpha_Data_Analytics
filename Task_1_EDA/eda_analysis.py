import pandas as pd
from pathlib import Path

# Get current Python file location
BASE_DIR = Path(__file__).resolve().parent


# Load dataset
file_path = BASE_DIR / "Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Display dataset shape
print("\nDataset Shape:", df.shape)

print("\nDataset loaded successfully!")
# 1. Dataset Information
print("\n--- DATASET INFORMATION ---")
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Get the folder where this Python file is saved
BASE_DIR = Path(__file__).resolve().parent

# Load the dataset
file_path = BASE_DIR / "Sample - Superstore.csv"
df = pd.read_csv(file_path, encoding="latin1")

print("\n========== DATASET OVERVIEW ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\nDataset Information:")
df.info()

print("\nColumn Names:")
print(df.columns.tolist())

print("\nStatistical Summary:")
print(df.describe())

# Check missing values
print("\n========== DATA QUALITY CHECK ==========")

missing_values = df.isnull().sum()
print("\nMissing Values:")
print(missing_values)

print("\nTotal Missing Values:", missing_values.sum())

# Check duplicate records
duplicates = df.duplicated().sum()
print("\nDuplicate Records:", duplicates)

# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%m/%d/%Y"
)

print("\nDate Conversion Completed!")

print("\nOrder Date Range:")
print("From:", df["Order Date"].min())
print("To:", df["Order Date"].max())

# Create folders for results
output_folder = BASE_DIR / "output"
graph_folder = BASE_DIR / "graphs"

output_folder.mkdir(exist_ok=True)
graph_folder.mkdir(exist_ok=True)

# 1. Category-wise Sales
print("\n========== CATEGORY-WISE SALES ==========")

category_sales = df.groupby("Category")["Sales"].sum().sort_values(
    ascending=False
)

print(category_sales)

print("\nHighest Sales Category:", category_sales.idxmax())

# 2. Region-wise Profit
print("\n========== REGION-WISE PROFIT ==========")

region_profit = df.groupby("Region")["Profit"].sum().sort_values(
    ascending=False
)

print(region_profit)

print("\nMost Profitable Region:", region_profit.idxmax())

# 3. Category-wise Profit
print("\n========== CATEGORY-WISE PROFIT ==========")

category_profit = df.groupby("Category")["Profit"].sum().sort_values(
    ascending=False
)

print(category_profit)

print("\nLowest Profit Category:", category_profit.idxmin())

# 4. Sub-category Analysis
print("\n========== SUB-CATEGORY ANALYSIS ==========")

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values()

print(subcategory_profit)

print("\nMost Profitable Sub-Category:", subcategory_profit.idxmax())
print("Lowest Profit Sub-Category:", subcategory_profit.idxmin())

# 5. Monthly Sales Trend
print("\n========== MONTHLY SALES TREND ==========")

df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Year-Month")["Sales"].sum()

print(monthly_sales)

print("\nHighest Sales Month:", monthly_sales.idxmax())

# 6. Discount and Profit Analysis
print("\n========== DISCOUNT AND PROFIT ANALYSIS ==========")

discount_profit = df.groupby("Discount")["Profit"].mean()

print(discount_profit)

# 7. Top 10 Products by Sales
print("\n========== TOP 10 PRODUCTS BY SALES ==========")

top_products = df.groupby("Product Name")["Sales"].sum().sort_values(
    ascending=False
).head(10)

print(top_products)

# Create graphs
print("\n========== CREATING GRAPHS ==========")

# Graph 1: Category-wise Sales
category_sales.plot(kind="bar", figsize=(8, 5))

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(graph_folder / "category_sales.png")
plt.close()

# Graph 2: Region-wise Profit
region_profit.plot(kind="bar", figsize=(8, 5))

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(graph_folder / "region_profit.png")
plt.close()

# Graph 3: Monthly Sales Trend
monthly_sales.plot(kind="line", figsize=(10, 5), marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(graph_folder / "monthly_sales.png")
plt.close()

# Graph 4: Top 10 Products
top_products.sort_values().plot(kind="barh", figsize=(9, 6))

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.tight_layout()
plt.savefig(graph_folder / "top_10_products.png")
plt.close()

# Save analysis results
result_file = output_folder / "eda_results.txt"

with open(result_file, "w", encoding="utf-8") as file:

    file.write("EXPLORATORY DATA ANALYSIS - SUPERSTORE\n\n")

    file.write(f"Dataset Rows: {df.shape[0]}\n")
    file.write(f"Dataset Columns: {df.shape[1]}\n\n")

    file.write("Missing Values:\n")
    file.write(missing_values.to_string())

    file.write(f"\n\nDuplicate Records: {duplicates}\n")

    file.write("\n\nCategory-wise Sales:\n")
    file.write(category_sales.to_string())

    file.write("\n\nRegion-wise Profit:\n")
    file.write(region_profit.to_string())

    file.write("\n\nCategory-wise Profit:\n")
    file.write(category_profit.to_string())

    file.write("\n\nSub-category Profit:\n")
    file.write(subcategory_profit.to_string())

    file.write("\n\nMonthly Sales:\n")
    file.write(monthly_sales.to_string())

    file.write("\n\nDiscount-wise Average Profit:\n")
    file.write(discount_profit.to_string())

    file.write("\n\nTop 10 Products by Sales:\n")
    file.write(top_products.to_string())

print("\nAll graphs saved successfully!")
print("Analysis results saved successfully!")
print("\nEDA Task Completed!")

