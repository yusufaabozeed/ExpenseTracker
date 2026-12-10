from Abdelrahman.calculate_category_totals import calculate_category_totals


def compare_category_expenses(transactions):
    totals = calculate_category_totals(transactions)
    if len(totals) == 0:
        return "No expenses found."
    categories = list(totals)
    highest = totals[categories[0]]
    lowest = highest
    for category in categories:
        amount = totals[category]
        if amount > highest:
            highest = amount
        if amount < lowest:
            lowest = amount
    high_names = []
    low_names = []
    for category in categories:
        if totals[category] == highest:
            high_names.append(category)
        if totals[category] == lowest:
            low_names.append(category)
    high_text = ", ".join(high_names)
    report = "Highest: %s (%.2f)" % (high_text, highest)
    report = report + "\nLowest: %s (%.2f)" % (", ".join(low_names), lowest)
    difference = highest - lowest
    if difference == 0:
        report = report + "\nAll category totals are equal."
    else:
        report = report + "\nDifference: %.2f" % difference
    return report
