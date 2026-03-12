import pandas as pd
from datetime import datetime
from modules.io.write_data import save_transactions
from modules.io.read_data import load_transactions


def add_transaction():
    try:
        amount = float(input("Enter amount (+ve for income, -ve for expense): "))
        category = input("Enter category (Income/Groceries/Rent/etc.): ").capitalize()

        if not category.isalpha():
          print("Invalid category! Please enter only text (no numbers).")
          return



        description = input("Enter description: ").capitalize()
        date = input("Enter date (YYYY-MM-DD, leave blank for today): ")

        if not date:
            date = datetime.today().strftime("%Y-%m-%d")

        new_txn = {
            "Date": date,
            "Category": category,
            "Description": description,
            "Amount": amount
        }

        df = load_transactions()
        df = pd.concat([df, pd.DataFrame([new_txn])], ignore_index=True)
        save_transactions(df)

        print("Transaction added successfully!")

    except ValueError:
        print("Invalid amount. Please enter a number.")

