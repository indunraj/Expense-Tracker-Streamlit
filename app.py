import streamlit as st
import json
from datetime import date

FILE_NAME = "expenses.json"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


st.title("💰 Expense Tracker")

expenses = load_expenses()

st.header("Add Expense")

expense_date = st.date_input("Date", date.today())
category = st.selectbox(
    "Category",
    ["Food", "Travel", "Shopping", "Bills", "Other"]
)
amount = st.number_input("Amount", min_value=0.0, step=10.0)
description = st.text_input("Description")

if st.button("Add Expense"):
    if amount > 0:
        new_expense = {
            "date": str(expense_date),
            "category": category,
            "amount": amount,
            "description": description
        }

        expenses.append(new_expense)
        save_expenses(expenses)

        st.success("Expense added successfully!")
    else:
        st.warning("Please enter an amount greater than 0.")

st.header("📊 Expense Summary")

if expenses:
    total = sum(expense["amount"] for expense in expenses)

    st.write(f"**Total Expenses: ₹{total:.2f}**")

    st.subheader("All Expenses")

    for expense in expenses:
        st.write(
            f"{expense['date']} | "
            f"{expense['category']} | "
            f"₹{expense['amount']:.2f} | "
            f"{expense['description']}"
        )
else:
    st.info("No expenses recorded yet.")