def delete_transaction(transactions, transaction_id):
    for transaction in transactions:
        if transaction["id"] == transaction_id:
            transactions.remove(transaction)
            print("Transaction deleted successfully!")
            return True

    print("Transaction not found!")
    return False
