def show_main_menu():
    while True:
        print("\n=== Personal Finance Manager ===")
        print("1. Add Transaction")
        print("2. View Reports")
        print("3. Top Spending Category")
        print("4. Savings Goal Tracker")
        print("5. AI Budget Advice")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            from modules.finance.transactions import add_transaction
            add_transaction()
        elif choice == "2":
            from modules.finance.reports import generate_report
            generate_report()
        elif choice == "3":
            from modules.finance.category_analyzer import CategoryAnalyzer
            analyzer = CategoryAnalyzer()
            analyzer.show_analysis() 
        elif choice == "4":
            from modules.finance.savings import SavingsGoal
            goal = SavingsGoal(goal_amount=50000)
            goal.check_progress()
        elif choice == "5":
            from modules.ai.insights import get_ai_advice
            get_ai_advice()
        elif choice == "6":
            print("Goodbye")
            break
        else:
            print("Invalid choice. Try again.")

