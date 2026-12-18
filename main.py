import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    title = input("Title: ").strip()
    amount = float(input("Amount: "))
    category = input("Category (e.g. Food, Travel, Bills): ").strip()
    expenses.append({
        "title": title,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    })
    save_expenses(expenses)
    print("Expense added!\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    total = 0
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['date']} | {exp['category']} | {exp['title']} - ₹{exp['amount']:.2f}")
        total += exp["amount"]
    print(f"Total: ₹{total:.2f}\n")


def main():
    expenses = load_expenses()
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
