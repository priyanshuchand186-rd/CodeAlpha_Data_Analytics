# CodeAlpha Internship - Task 3
# Data Visualization using Python
import pandas as pd
import matplotlib.pyplot as plt
import os

# Read the dataset
data = pd.read_csv(
    r"C:\Users\priya\OneDrive\Desktop\Data_Analyst_AI\CodeAlpha_Data_Analytics\Sample - Superstore.csv",
    encoding="latin1")

#Create Folder for Graphs
if not os.path.exists("charts"):
    os.makedirs("charts")

#Graph 1: Sales by Category
sales = data.groupby("Category")["Sales"].sum()

sales.plot(kind ="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("sales")
plt.tight_layout()
plt.savefig("charts/sales_by_category.png")
plt.show()

# Garph 2:
profit = data.groupby("Region")["Profit"].sum()

profit.plot(kind="bar")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("charts/profit_by_region.png")
plt.show()

#Graph 3: Monthly Sales
data["Order Date"] = pd.to_datetime(data["Order Date"])

monthly_sales = data.groupby(data["Order Date"].dt.month)["Sales"].sum()
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("charts/monthly_sales.png")
plt.show()

# Graph 4: Profit by Sub-Category
sub_profit = data.groupby("Sub-Category")["Profit"].sum()

plt.figure(figsize=(12, 7))

sub_profit.sort_values().plot(kind="bar")
plt.title("Profit by Sub-Category")
plt.xlabel("Sub-Category")
plt.ylabel("Profit")
plt.xticks(rotation=45, ha= "right", fontsize=9)
plt.tight_layout()
plt.savefig("charts/profit_by_subcategory.png")
plt.show()

# Graph 5: Sales by Segment
segment = data.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(7, 7))

plt.pie(segment, labels=segment.index, autopct="%1.1f%%",startangle=90,wedgeprops={"width":0.4})

plt.title("Sales Destribution by Segment")
plt.tight_layout()
plt.savefig("charts/sles_by_segement.png")
plt.show()


# Graph 6: Sales vs Profit

plt.figure(figsize=(8, 5))

plt.scatter(data["Sales"], data["Profit"])

plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.tight_layout()
plt.savefig("charts/sales_vs_profit.png")
plt.show()

print("All graphs created successfully")
