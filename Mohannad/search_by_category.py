def search_by_category(transactions, category):
    results = []
    for transaction in transactions:
        if transaction["type"] == "expense":
            if transaction["category"].lower() == category.lower():
                results.append(transaction)

    if len(results) == 0:
        print("No expenses found in this category!")
    else:
        print("Matching expenses:")
        for expense in results:
            print("ID:", expense["id"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("Date:", expense["date"])
            print("---")

    return results
