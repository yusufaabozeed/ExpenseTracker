from datetime import datetime


def validate_user_input(prompt_message, input_type="str"):
    while True:
        user_value = input(prompt_message).strip()
        if not user_value:
            print("Error: Input cannot be empty. Please try again.")
            continue

        if input_type == "float":
            try:
                numeric_value = float(user_value)
                if numeric_value <= 0:
                    print("Error: Amount must be greater than zero.")
                    continue
                return numeric_value
            except ValueError:
                print("Error: Invalid number. Please enter a valid numeric amount.")

        elif input_type == "int":
            try:
                return int(user_value)
            except ValueError:
                print("Error: Invalid integer. Please enter a valid whole number.")

        elif input_type == "date":
            try:
                datetime.strptime(user_value, "%Y-%m-%d")
                return user_value
            except ValueError:
                print("Error: Invalid date format. Use YYYY-MM-DD (e.g., 2026-11-19).")

        else:
            return user_value
