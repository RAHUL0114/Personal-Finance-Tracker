from modules.io.read_data import load_transactions

class CategoryAnalyzer:
    def __init__(self):
        self.df = load_transactions()

    def top_spending_category(self):
        expenses = self.df[self.df["Amount"] < 0]
        if expenses.empty:
            return None, 0
        grouped = expenses.groupby("Category")["Amount"].sum().abs()
        top_category = grouped.idxmax()
        return top_category, grouped.max()

    def show_analysis(self):
        cat, amount = self.top_spending_category()
        if cat:
            print(f"\n You spend the most on: {cat} → {amount}")
        else:
            print("\n No expenses recorded yet.")
