def reset_system_data(transactions, filename="transactions.csv"):
    print("\nWARNING: This will permanently delete all recorded transactions!")
    confirmation = input("Type 'CONFIRM' to proceed or anything else to cancel: ").strip()
    if confirmation == "CONFIRM":
        transactions.clear()
        with open(filename, "w", encoding="utf-8") as file:
            file.write("")
        print("System data has been completely reset.")
    else:
        print("Reset cancelled. Your data is safe.")
    return transactions
