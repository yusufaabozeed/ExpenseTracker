def calculate_category_totals(transactions):
    totals = {}
    for transaction in transactions:
        if "type" in transaction and "amount" in transaction:
            if transaction["type"] == "expense":
                category = "Other"
                if "category" in transaction:
                    category = transaction["category"].strip()
                    if category == "":
                        category = "Other"
                try:
                    amount = float(transaction["amount"])
                except ValueError:
                    amount = 0.0
                if category not in totals:
                    totals[category] = 0.0
                totals[category] = totals[category] + amount
    return totals
