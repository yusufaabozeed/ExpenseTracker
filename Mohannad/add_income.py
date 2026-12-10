def add_income(transactions, amount, source, date, transaction_id):
    if amount <= 0:
        print("Invalid amount!")
        return False

    income = {
        "id": transaction_id,
        "type": "income",
        "amount": float(amount),
        "category": source,
        "date": date,
    }
    transactions.append(income)
    print("Income added successfully!")
    return True
