def add_expense(transactions, amount, category, date, transaction_id):
    if amount <= 0:
        print("Invalid amount!")
        return False

    valid_categories = ["Food", "Transport", "Shopping", "Other"]
    if category not in valid_categories:
        print("Invalid category!")
        return False

    expense = {
        "id": transaction_id,
        "type": "expense",
        "amount": float(amount),
        "category": category,
        "date": date,
    }
    transactions.append(expense)
    print("Expense added successfully!")
    return True
