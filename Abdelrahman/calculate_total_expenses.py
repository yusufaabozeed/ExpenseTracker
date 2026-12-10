def calculate_total_expenses(transactions):
    total = 0.0
    for transaction in transactions:
        if "type" in transaction and "amount" in transaction:
            if transaction["type"] == "expense":
                try:
                    amount = float(transaction["amount"])
                except ValueError:
                    amount = 0.0
                total = total + amount
    return total
