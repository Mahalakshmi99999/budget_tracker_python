class BudgetTracker:
  def __init__(self):
    self.income=0
    self.expenses={}
    self.budget_limit=0
  def add_income(self,amount):
    self.income = float(amount)
  def add_expense(self,category,amount):
    amount = float(amount)
    if category in self.expenses:
      self.expenses[category]+=amount
    else:
      self.expenses[category]=amount
  def view_balance(self):
    total_expenses=sum(self.expenses.values())
    balance=self.income-total_expenses
    return balance
  def category_wise_report(self):
    print("Category Wise Report:")
    for category,amount in self.expenses.items():
      print(f"{category}:{amount}")
  def monthly_summary(self):
    total_expenses=sum(self.expenses.values())
    print(f"Total Monthly Expenses: {total_expenses}")
  def budget_limit(self,limit):
    self.budget_limit = float(limit)
    total_expenses = sum(self.expenses.values())
    if total_expenses > self.budget_limit:
      print(" Warning: Your current expenses already exceed this budget limit!")
    else:
      print(f" Budget limit set to {self.budget_limit}")
  def exit(self):
    print("Exiting the Budget Tracker.")
    exit()
tracker=BudgetTracker()
while True:
    print("\n==== Personal Budget Tracker ====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. Category Wise Report")
    print("5. Monthly Summary")
    print("6. Set Budget Limit")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        amount = input("Enter income amount: ")
        tracker.add_income(amount)
    elif choice == "2":
        category = input("Enter expense category: ")
        amount = input("Enter expense amount: ")
        tracker.add_expense(category, amount)
    elif choice == "3":
        balance = tracker.view_balance()
        print(f"Current Balance: {balance}")
    elif choice == "4":
        tracker.category_wise_report()
    elif choice == "5":
        tracker.monthly_summary()
    elif choice == "6":
        limit = input("Enter budget limit: ")
        tracker.budget_limit(limit)
    elif choice == "7":
        tracker.exit()
        break
    else:
       print(" Invalid choice! Please enter a number between 1 and 7.")