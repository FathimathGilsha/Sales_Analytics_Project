import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales.csv")

# Data Cleaning

# Check missing values
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Create Total Sales
df["Total_Sales"] = df["Price"] * df["Quantity"]

# Create Profit
df["Profit"] = (df["Price"] - df["Cost"]) * df["Quantity"]

# Show dataset
print(df)

# Total revenue
print("\nTotal Revenue:", df["Total_Sales"].sum())

# Total profit
print("Total Profit:", df["Profit"].sum())

# Product-wise sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nProduct Wise Sales:")
print(product_sales)

# Bar chart
product_sales.plot(kind="bar")

plt.title("Product Sales Analysis")

plt.xlabel("Products")

plt.ylabel("Sales")

plt.show()

# Pie chart
product_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("Sales Distribution")

plt.ylabel("")

plt.show()

# Daily sales analysis
daily_sales = df.groupby("Date")["Total_Sales"].sum()

print("\nDaily Sales:")
print(daily_sales)

# Line graph
daily_sales.plot(kind="line", marker="o")

plt.title("Daily Sales Trend")

plt.xlabel("Date")

plt.ylabel("Sales")

plt.show()