import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("expenses.csv")

# Title
st.title("Personal Finance Tracker Dashboard")

# Show data
st.subheader("Expense Data")
st.write(df)

# Total Expense
total = df["Amount"].sum()
st.subheader(f"Total Expense: ₹{total}")

# Pie Chart
st.subheader("Spending Pattern")

category_sum = df.groupby("Category")["Amount"].sum()

fig, ax = plt.subplots()
ax.pie(category_sum, labels=category_sum.index, autopct='%1.1f%%')

st.pyplot(fig)

# Savings Prediction
income = 5000
savings = income - total

st.subheader(f"Predicted Savings: ₹{savings}")