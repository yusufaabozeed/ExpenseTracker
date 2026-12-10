def save_data_and_print(transactions, filename="transactions.csv"):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for item in transactions:
                line = (
                    f"{item['id']},{item['type']},{item['amount']},"
                    f"{item['category']},{item['date']}\n"
                )
                file.write(line)
        print(f"\nData successfully saved to '{filename}'.")
    except IOError as error:
        print(f"File Error: Could not save data ({error}).")

    print("\n" + "=" * 62)
    print(f"{'ID':<5} | {'Type':<10} | {'Amount':<10} | {'Category':<15} | {'Date':<12}")
    print("-" * 62)
    if not transactions:
        print("No transactions recorded yet.")
    else:
        for item in transactions:
            print(
                f"{item['id']:<5} | {item['type']:<10} | {item['amount']:<10.2f} | "
                f"{item['category']:<15} | {item['date']:<12}"
            )
    print("=" * 62 + "\n")
