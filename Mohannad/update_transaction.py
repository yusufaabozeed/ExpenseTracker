def update_transaction(transactions, transaction_id, amount=None, category=None, date=None):
    for transaction in transactions:
        if transaction["id"] == transaction_id:
            if amount is not None:
                if amount <= 0:
                    print("Invalid amount!")
                    return False
                transaction["amount"] = float(amount)

            if category is not None:
                valid_categories = ["Food", "Transport", "Shopping", "Other"]
                if transaction["type"] != "expense":
                    print("Category can only be changed for expenses!")
                    return False
                if category not in valid_categories:
                    print("Invalid category!")
                    return False
                transaction["category"] = category

            if date is not None:
                transaction["date"] = date

            print("Transaction updated successfully!")
            return True

    print("Transaction not found!")
    return False
