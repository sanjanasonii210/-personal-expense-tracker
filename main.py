
import csv
import os

FILE = "expenses.csv"

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    note = input("Enter description: ")

    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["Date", "Category", "Amount", "Description"])

        writer.writerow([date, category, amount, note])

    print("Expense added successfully!")

def view_expenses():
    if not os.path.exists(FILE):
        print("No expenses found.")
        return

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(" | ".join(row))

def total_expenses():
    total = 0

    if not os.path.exists(FILE):
        print("No expenses found.")
        return

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader, None)

        for row in reader:
            total += float(row[2])

    print("Total Expenses: Rs.", total)

while True:
    print("\n--- PERSONAL EXPENSE TRACKER ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        break
    else:
        print("Invalid choice!")
