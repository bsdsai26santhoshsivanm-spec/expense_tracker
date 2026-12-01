# Daily Expense Tracker
# Add daily expenses, save them in a CSV file, view category-wise summary and a chart.
# Libraries: pandas, matplotlib

import os
from datetime import date

import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"
COLUMNS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Education", "Entertainment", "Other"]


def load_data():
    """Load expenses from CSV, or return an empty table if no file exists."""
    if os.path.exists(FILE_NAME):
        return pd.read_csv(FILE_NAME)
    return pd.DataFrame(columns=COLUMNS)


def add_expense(df):
    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {cat}")

    try:
        choice = int(input("Choose category number: "))
        category = CATEGORIES[choice - 1]
        description = input("Description: ")
        amount = float(input("Amount (Rs): "))
    except (ValueError, IndexError):
        print("Invalid input. Expense not added.")
        return df

    new_row = pd.DataFrame(
        [[str(date.today()), category, description, amount]], columns=COLUMNS
    )
    df = pd.concat([df, new_row], ignore_index=True)
    df["amount"] = df["amount"].astype(float)
    df.to_csv(FILE_NAME, index=False)
    print("Expense added.")
    return df


def view_expenses(df):
    if df.empty:
        print("\nNo expenses yet.")
        return
    print("\n----- All Expenses -----")
    print(df.to_string(index=False))
    print(f"\nTotal spent: Rs {df['amount'].sum():.2f}")


def show_summary(df):
    if df.empty:
        print("\nNo expenses yet.")
        return
    summary = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    print("\n----- Category-wise Summary -----")
    print(summary.round(2))
    top = summary.idxmax()
    print(f"\nHighest spending: {top} (Rs {summary.max():.2f})")
    print(f"Average per expense: Rs {df['amount'].mean():.2f}")


def show_chart(df):
    if df.empty:
        print("\nNo expenses yet.")
        return
    summary = df.groupby("category")["amount"].sum()
    summary.plot(kind="bar", color="steelblue")
    plt.title("Expenses by Category")
    plt.ylabel("Amount (Rs)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("expense_chart.png")
    print("\nChart saved as expense_chart.png")
    plt.show()


def main():
    df = load_data()
    while True:
        print("\n===== Daily Expense Tracker =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Category-wise summary")
        print("4. Show chart")
        print("5. Exit")
        option = input("Choose an option: ")

        if option == "1":
            df = add_expense(df)
        elif option == "2":
            view_expenses(df)
        elif option == "3":
            show_summary(df)
        elif option == "4":
            show_chart(df)
        elif option == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


main()
