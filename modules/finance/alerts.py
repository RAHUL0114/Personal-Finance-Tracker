from modules.io.read_data import load_transactions

def budget_alert(limit=5000):
    df = load_transactions()
    if df.empty:
        return

    total_expenses = abs(df[df['Amount'] < 0]['Amount'].sum())
    if total_expenses >= limit:
        print(f"Alert: Expenses crossed limit of {limit}! Current = {total_expenses}")
