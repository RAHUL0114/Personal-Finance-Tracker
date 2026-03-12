import os
from groq import Groq
from modules.io.read_data import load_transactions
from config import GROQ_API_KEY
from modules.finance.alerts import budget_alert
from modules.finance.category_analyzer import CategoryAnalyzer
from modules.finance.savings import SavingsGoal


def get_ai_advice():
    df = load_transactions()
    if df.empty:
        print("No transactions found for analysis.")
        return

    # --- Basic stats ---
    income = df[df['Amount'] > 0]['Amount'].sum()
    expenses = abs(df[df['Amount'] < 0]['Amount'].sum())
    balance = df['Amount'].sum()

    # --- Top Spending Category ---
    analyzer = CategoryAnalyzer()
    top_cat, top_amount = analyzer.top_spending_category()
    top_cat_info = f"Top spending category: {top_cat} = {top_amount}" if top_cat else "No expenses yet"

    # --- Savings Goal Progress ---
    goal_tracker = SavingsGoal(goal_amount=50000)
    savings_needed = goal_tracker.goal - balance
    savings_info = (
        f"Current balance: {balance}, Goal: {goal_tracker.goal}, Remaining: {savings_needed if savings_needed > 0 else 0}"
    )

    # --- Budget Alert ---
    alert_limit = 10000
    total_expenses = abs(df[df["Amount"] < 0]["Amount"].sum())
    alert_info = (
        f"Expenses crossed limit of {alert_limit}! Current = {total_expenses}"
        if total_expenses > alert_limit
        else f"Expenses are within the limit of {alert_limit}"
    )

    # --- Combine data ---
    user_data = (
        f"Income: {income}, Expenses: {expenses}, Balance: {balance}. "
        f"{top_cat_info}. {savings_info}. {alert_info}."
    )

    print("\n AI Financial Advice:")

    client = Groq(api_key=GROQ_API_KEY)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful financial advisor. Give practical, concise budgeting advice."},
            {"role": "user", "content": f"Analyze this financial data and give advice: {user_data}"}
        ]
    )

    print(response.choices[0].message.content)
