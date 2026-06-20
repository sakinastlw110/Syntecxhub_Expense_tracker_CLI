import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "transactions.csv"

# Create CSV file

def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount"])


# Add transaction

def add_transaction():
    date = input("Enter date (YYYY-MM-DD): ")

    while True:
        ttype = input("Income or Expense? ").capitalize()
        if ttype in ["Income", "Expense"]:
            break
        print("Enter Income or Expense.")

    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, ttype, category, amount])

    print("Transaction added successfully!\n")


# View transactions

def view_transactions():
    print("\nTransactions:\n")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)

    print()


# Monthly summary

def monthly_summary():
    df = pd.read_csv(FILE_NAME)

    month = input("Enter month (YYYY-MM): ")

    df = df[df["Date"].str.startswith(month)]

    income = df[df["Type"] == "Income"]["Amount"].sum()
    expense = df[df["Type"] == "Expense"]["Amount"].sum()

    print("\nMonthly Summary")
    print("----------------")
    print("Income :", income)
    print("Expense:", expense)
    print("Balance:", income - expense)
    print()


# Export Excel

def export_excel():
    df = pd.read_csv(FILE_NAME)
    df.to_excel("Expense_Report.xlsx", index=False)

    print("Excel file exported!\n")


# Expense chart

def expense_chart():
    df = pd.read_csv(FILE_NAME)

    expense_df = df[df["Type"] == "Expense"]

    category_total = expense_df.groupby("Category")["Amount"].sum()

    plt.figure(figsize=(6,6))
    plt.pie(
        category_total,
        labels=category_total.index,
        autopct="%1.1f%%"
    )

    plt.title("Expense Distribution")
    plt.savefig("expense_chart.png")
    plt.close()

    print("Chart saved as expense_chart.png\n")


# Main menu

def menu():
    create_file()

    while True:
        print("===== Expense Tracker =====")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Monthly Summary")
        print("4. Export Excel")
        print("5. Generate Expense Chart")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_transaction()

        elif choice == "2":
            view_transactions()

        elif choice == "3":
            monthly_summary()

        elif choice == "4":
            export_excel()

        elif choice == "5":
            expense_chart()

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice.\n")


menu()