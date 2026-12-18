import json
import os

FILE_NAME = "expenses.json"

def load_data(filename):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return []
def save_data(filename, data):
    try:
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        return True
    except OSError:
        return False

def add_expense(filename, title, amount):
    expenses = load_data(filename)
    expenses.append({"title": title, "amount": amount})
    return save_data(filename, expenses)
def view_expenses(filename):
    expenses = load_data(filename)
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    number = 0
    for expense in expenses:
        number += 1
        print(f"{number}. {expense['title']}: {expense['amount']}")
def total_expenses(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total
def menu():
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")
    choice = input("Enter your choice: ")
    return choice
def ask_amount():
    while True:
        try:
            amount = float(input("Enter expense amount: "))
            if amount <= 0:
                print("Amount cannot be zero or negative. Please enter a valid number.")
                # amount = float(input("Enter expense amount: "))
            else:
                return amount
        except ValueError:
            print("Invalid amount. Please enter a valid number.")

def main():
    while True:
        choice = menu()
        if choice == "1":
            title = input("Enter expense title: ")
            amount = ask_amount()
            if add_expense(FILE_NAME, title, amount):
                print("Expense added successfully.")
            else:
                print("Failed to add expense.")
        elif choice == "2":
            view_expenses(FILE_NAME)
        elif choice == "3":
            expenses = load_data(FILE_NAME)
            total = total_expenses(expenses)
            print(f"Total Expenses: {total}")
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")
# if __name__ == "__main__":
main()