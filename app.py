import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Sales Data Analytics Dashboard")

# Load dataset
df = pd.read_csv("sales.csv")

# Data cleaning
df = df.drop_duplicates()

# Create columns
df["Total_Sales"] = df["Price"] * df["Quantity"]
df["Profit"] = (df["Price"] - df["Cost"]) * df["Quantity"]

# Show dataset
st.subheader("Sales Dataset")
st.write(df)

# Revenue and profit
st.subheader("Business Summary")

st.write("Total Revenue:", df["Total_Sales"].sum())
st.write("Total Profit:", df["Profit"].sum())

# Product-wise sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

# Bar chart
st.subheader("Product Sales Analysis")

fig, ax = plt.subplots()

product_sales.plot(kind="bar", ax=ax)

plt.xlabel("Products")
plt.ylabel("Sales")

st.pyplot(fig)

# Pie chart
st.subheader("Sales Distribution")

fig2, ax2 = plt.subplots()

product_sales.plot(kind="pie", autopct="%1.1f%%", ax=ax2)

plt.ylabel("")

st.pyplot(fig2)

# Daily sales
daily_sales = df.groupby("Date")["Total_Sales"].sum()

# Line graph
st.subheader("Daily Sales Trend")

fig3, ax3 = plt.subplots()

daily_sales.plot(kind="line", marker="o", ax=ax3)

plt.xlabel("Date")
plt.ylabel("Sales")

st.pyplot(fig3)