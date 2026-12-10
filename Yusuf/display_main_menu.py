from Yusuf.validate_user_input import validate_user_input
from Yusuf.load_data_from_file import load_data_from_file
from Yusuf.save_data_and_print import save_data_and_print
from Yusuf.reset_system_data import reset_system_data

from Mohannad.add_expense import add_expense
from Mohannad.add_income import add_income
from Mohannad.update_transaction import update_transaction
from Mohannad.delete_transaction import delete_transaction
from Mohannad.search_by_category import search_by_category

from Abdelrahman.calculate_category_totals import calculate_category_totals
from Abdelrahman.calculate_remaining_budget import calculate_remaining_budget
from Abdelrahman.calculate_total_expenses import calculate_total_expenses
from Abdelrahman.calculate_total_income import calculate_total_income
from Abdelrahman.compare_category_expenses import compare_category_expenses


def display_main_menu():
    filename = "transactions.csv"
    transactions = load_data_from_file(filename)

    while True:
        print("\n" + "=" * 48)
        print("      Code Of War: Smart Expense Tracker")
        print("=" * 48)
        print("1. Add Expense")
        print("2. Add Income")
        print("3. Update Transaction")
        print("4. Delete Transaction")
        print("5. Search Expenses by Category")
        print("6. View Financial Analytics & Reports")
        print("7. Save & Print Full Transactions Table")
        print("8. Reset All System Data")
        print("9. Save & Exit")
        print("-" * 48)

        choice = validate_user_input("Select an option (1-9): ", input_type="int")

        if choice == 1:
            next_id = max([t["id"] for t in transactions], default=0) + 1
            amount = validate_user_input("Enter expense amount: ", input_type="float")
            print("Allowed categories: Food, Transport, Shopping, Other")
            category = validate_user_input("Enter category: ", input_type="str").capitalize()
            date = validate_user_input("Enter date (YYYY-MM-DD): ", input_type="date")
            add_expense(transactions, amount, category, date, next_id)

        elif choice == 2:
            next_id = max([t["id"] for t in transactions], default=0) + 1
            amount = validate_user_input("Enter income amount: ", input_type="float")
            source = validate_user_input("Enter income source (e.g., Salary, Bonus): ", input_type="str")
            date = validate_user_input("Enter date (YYYY-MM-DD): ", input_type="date")
            add_income(transactions, amount, source, date, next_id)

        elif choice == 3:
            tx_id = validate_user_input("Enter Transaction ID to update: ", input_type="int")
            new_amount_raw = input("Enter new amount (or press Enter to skip): ").strip()
            new_amount = float(new_amount_raw) if new_amount_raw else None
            new_cat_raw = input("Enter new category (or press Enter to skip): ").strip()
            new_cat = new_cat_raw.capitalize() if new_cat_raw else None
            new_date_raw = input("Enter new date YYYY-MM-DD (or press Enter to skip): ").strip()
            new_date = new_date_raw if new_date_raw else None
            update_transaction(transactions, tx_id, new_amount, new_cat, new_date)

        elif choice == 4:
            tx_id = validate_user_input("Enter Transaction ID to delete: ", input_type="int")
            delete_transaction(transactions, tx_id)

        elif choice == 5:
            category = validate_user_input("Enter category to search (Food, Transport, Shopping, Other): ", input_type="str").capitalize()
            search_by_category(transactions, category)

        elif choice == 6:
            print("\n" + "=" * 48)
            print("           FINANCIAL ANALYTICS REPORT")
            print("=" * 48)
            total_income = calculate_total_income(transactions)
            total_expenses = calculate_total_expenses(transactions)
            remaining_budget = calculate_remaining_budget(transactions)

            print(f"Total Income:      {total_income:.2f}")
            print(f"Total Expenses:    {total_expenses:.2f}")
            print(f"Remaining Budget:  {remaining_budget:.2f}")

            print("\n--- Expenses Breakdown by Category ---")
            category_totals = calculate_category_totals(transactions)
            if not category_totals:
                print("No expense categories recorded yet.")
            else:
                for category, total in category_totals.items():
                    print(f"  * {category:<15}: {total:.2f}")

            print("\n--- Category Spending Comparison ---")
            print(compare_category_expenses(transactions))
            print("=" * 48)

        elif choice == 7:
            save_data_and_print(transactions, filename)

        elif choice == 8:
            transactions = reset_system_data(transactions, filename)

        elif choice == 9:
            save_data_and_print(transactions, filename)
            print("Exiting Smart Expense Tracker. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 9.")
