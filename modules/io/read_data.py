import pandas as pd
from config import TRANSACTION_FILE

def load_transactions():
    try:
        return pd.read_csv(TRANSACTION_FILE)
    except FileNotFoundError:
        return pd.DataFrame(columns=["Date", "Category", "Description", "Amount"])
