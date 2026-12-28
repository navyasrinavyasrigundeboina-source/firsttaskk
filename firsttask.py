
import json
from pathlib import Path
from datetime import datetime,date


# ==========================================
# PERSONAL EXPENSE TRACKER
# ==========================================

DATA_FILE = Path(__file__).resolve().parent / "expenses.json"


# ==========================================
# 1. DATA VALIDATION
# ==========================================

def validate_amount(amount):
    try:
        value = float(amount)

        if value <= 0:
            raise ValueError("Amount must be greater than zero.")

        return value

    except (ValueError, TypeError):
        raise ValueError("Enter a valid positive amount.")


def validate_category(category):

    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category cannot be empty.")

    return category.strip().title()


def validate_description(description):

    if not isinstance(description, str) or not description.strip():
        raise ValueError("Description cannot be empty.")

    return description.strip()


def validate_date(date_value):

    try:
        parsed_date = datetime.strptime(
            date_value, "%Y-%m-%d"
        ).date()

        if parsed_date > date.today():
            raise ValueError("Future dates are not allowed.")

        return parsed_date.isoformat()

    except (ValueError, TypeError):
        raise ValueError("Enter date in YYYY-MM-DD format.")


# ==========================================
# 2. FILE HANDLING
# ==========================================

def load_expenses():

    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            expenses = json.load(file)

        if not isinstance(expenses, list):
            raise ValueError("Invalid expense file format.")

        return expenses

    except json.JSONDecodeError:
        raise ValueError("Expense file contains invalid JSON.")

    except OSError:
        raise ValueError("Unable to read expense file.")


def save_expenses(expenses):

    temp_file = DATA_FILE.with_suffix(".tmp")

    try:
        with temp_file.open("w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)

        temp_file.replace(DATA_FILE)

    except OSError:
        if temp_file.exists():
            temp_file.unlink()
        raise ValueError("Unable to save expense data.")


# ==========================================
# 3. ADD EXPENSE
# ==========================================

def add_expense():

    try:
        amount = validate_amount(
            input("Enter amount: ")
        )

        category = validate_category(
            input("Enter category: ")
        )

        description = validate_description(
            input("Enter description: ")
        )

        expense_date = input(
            "Enter date (YYYY-MM-DD), blank for today: "
        ).strip()

        if not expense_date:
            expense_date = date.today().isoformat()

        expense_date = validate_date(expense_date)

        expenses = load_expenses()

        expense_ids = [
            expense["expense_id"] for expense in expenses
        ]

        new_id = max(expense_ids, default=0) + 1

        expense = {
            "expense_id": new_id,
            "amount": amount,
            "category": category,
            "description": description,
            "expense_date": expense_date
        }

        expenses.append(expense)

        save_expenses(expenses)

        print("\nExpense added successfully!")
        print("Expense ID:", new_id)

    except ValueError as error:
        print("\nError:", error)


# ==========================================
# 4. VIEW ALL EXPENSES
# ==========================================

def view_expenses(expenses):

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 85)

    print(
        f"{'ID':<8}"
        f"{'DATE':<15}"
        f"{'CATEGORY':<15}"
        f"{'AMOUNT':<15}"
        f"{'DESCRIPTION'}"
    )

    print("-" * 85)

    for expense in expenses:

        print(
            f"{expense['expense_id']:<8}"
            f"{expense['expense_date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['amount']:<15.2f}"
            f"{expense['description']}"
        )

    print("-" * 85)


def view_all_expenses():

    try:
        expenses = load_expenses()
        view_expenses(expenses)

    except ValueError as error:
        print("Error:", error)


# ==========================================
# 5. SEARCH BY CATEGORY
# ==========================================

def search_by_category():

    try:
        category = validate_category(
            input("Enter category to search: ")
        )

        expenses = load_expenses()

        filtered_expenses = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

        view_expenses(filtered_expenses)

    except ValueError as error:
        print("Error:", error)


# ==========================================
# 6. CALCULATE TOTAL EXPENSES
# ==========================================

def calculate_total():

    try:
        expenses = load_expenses()

        total = sum(
            expense["amount"] for expense in expenses
        )

        print(f"\nTotal Expenses: Rs. {total:.2f}")

    except ValueError as error:
        print("Error:", error)


# ==========================================
# 7. CATEGORY-WISE SUMMARY
# ==========================================

def category_summary():

    try:
        expenses = load_expenses()

        if not expenses:
            print("\nNo expenses available.")
            return

        categories = {
            expense["category"] for expense in expenses
        }

        summary = {
            category: sum(
                expense["amount"]
                for expense in expenses
                if expense["category"] == category
            )
            for category in categories
        }

        print("\nCATEGORY-WISE EXPENSE SUMMARY")

        for category, amount in sorted(summary.items()):

            print(f"{category}: Rs. {amount:.2f}")

    except ValueError as error:
        print("Error:", error)


# ==========================================
# 8. DELETE EXPENSE
# ==========================================

def delete_expense():

    try:
        expense_id = int(
            input("Enter expense ID to delete: ")
        )

        if expense_id <= 0:
            print("Expense ID must be positive.")
            return

        expenses = load_expenses()

        updated_expenses = [
            expense for expense in expenses
            if expense["expense_id"] != expense_id
        ]

        if len(updated_expenses) == len(expenses):
            print("Expense ID not found.")
            return

        save_expenses(updated_expenses)

        print("Expense deleted successfully!")

    except ValueError as error:
        print("Error:", error)


# ==========================================
# 9. SEARCH BY DATE RANGE
# ==========================================

def search_by_date():

    try:
        start_date = validate_date(
            input("Enter start date (YYYY-MM-DD): ")
        )

        end_date = validate_date(
            input("Enter end date (YYYY-MM-DD): ")
        )

        if start_date > end_date:
            print("Start date cannot be after end date.")
            return

        expenses = load_expenses()

        filtered_expenses = [
            expense for expense in expenses
            if start_date <= expense["expense_date"] <= end_date
        ]

        view_expenses(filtered_expenses)

    except ValueError as error:
        print("Error:", error)


# ==========================================
# 10. MAIN MENU
# ==========================================

def display_menu():

    print("\n======================================")
    print("       PERSONAL EXPENSE TRACKER")
    print("======================================")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search by Category")
    print("4. View Total Expenses")
    print("5. Category-wise Summary")
    print("6. Delete Expense")
    print("7. Search by Date Range")
    print("8. Exit")

    print("======================================")


# ==========================================
# 11. MAIN FUNCTION
# ==========================================

def main():

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_all_expenses()

        elif choice == "3":
            search_by_category()

        elif choice == "4":
            calculate_total()

        elif choice == "5":
            category_summary()

        elif choice == "6":
            delete_expense()

        elif choice == "7":
            search_by_date()

        elif choice == "8":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Please enter a number from 1 to 8.")


# ==========================================
# 12. PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
