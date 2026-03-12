from config import TRANSACTION_FILE

def save_transactions(df):
    df.to_csv(TRANSACTION_FILE, index=False)
