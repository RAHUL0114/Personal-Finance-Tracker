from modules.io.read_data import load_transactions
from modules.finance.alerts import budget_alert

def generate_report():
    df = load_transactions()
    if df.empty:
        print("No transactions found.")
        return

    income = df[df['Amount'] > 0]['Amount'].sum()
    expenses = df[df['Amount'] < 0]['Amount'].sum()
    balance = income + expenses

    print("\n=== Financial Report ===")
    print(f"Total Income : {income}")
    print(f"Total Expenses : {abs(expenses)}")
    print(f"Balance : {balance}")

    print("\n📊 Categories used:")
    print(", ".join(df['Category'].unique()))

  
    budget_alert(limit=5000)