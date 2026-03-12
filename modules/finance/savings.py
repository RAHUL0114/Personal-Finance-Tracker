# modules/finance/savings.py
from modules.io.read_data import load_transactions

class SavingsGoal:
    def __init__(self, goal_amount=50000):
        self.df = load_transactions()
        self.goal = goal_amount

    def check_progress(self):
        balance = self.df["Amount"].sum()
        print("\n Savings Goal Tracker")
        print(f"Current Balance: {balance}")
        print(f"Goal: {self.goal}")
        if balance >= self.goal:
            print("Congratulations! You reached your savings goal!")
        else:
            print(f"Keep going! You need {self.goal - balance} more.")
