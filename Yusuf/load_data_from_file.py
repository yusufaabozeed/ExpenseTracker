def load_data_from_file(filename="transactions.csv"):
    transactions = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split(",")
                if len(parts) == 5:
                    record = {
                        "id": int(parts[0]),
                        "type": parts[1],
                        "amount": float(parts[2]),
                        "category": parts[3],
                        "date": parts[4],
                    }
                    transactions.append(record)
        print(f"Loaded {len(transactions)} records from '{filename}'.")
    except FileNotFoundError:
        print(f"No existing file '{filename}' found. Starting with an empty tracker.")
    except ValueError:
        print("Warning: Corrupted line skipped while reading data file.")
    return transactions
