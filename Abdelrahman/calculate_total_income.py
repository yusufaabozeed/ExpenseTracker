def calculate_total_income(transactions):
    total = 0.0
    for transaction in transactions:
        if "type" in transaction and "amount" in transaction:
            if transaction["type"] == "income":
                try:
                    amount = float(transaction["amount"])
                except ValueError:
                    amount = 0.0
                total = total + amount
    return total
