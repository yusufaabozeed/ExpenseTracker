from Abdelrahman.calculate_total_income import calculate_total_income
from Abdelrahman.calculate_total_expenses import calculate_total_expenses


def calculate_remaining_budget(transactions):
    if len(transactions) == 0:
        return 0.0
    income = calculate_total_income(transactions)
    expenses = calculate_total_expenses(transactions)
    return income - expenses
