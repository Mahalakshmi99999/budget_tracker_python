import streamlit as st


class BudgetTracker:
    def __init__(self):
        self.income = 0.0
        self.expenses = {}        # {category: total_amount}
        self.budget_limit = 0.0

    def add_income(self, amount):
        self.income = float(amount)

    def add_expense(self, category, amount):
        amount = float(amount)
        if category in self.expenses:
            self.expenses[category] += amount
        else:
            self.expenses[category] = amount

    def view_balance(self):
        total_expenses = sum(self.expenses.values())
        return self.income - total_expenses

    def set_budget_limit(self, limit):
        self.budget_limit = float(limit)

    def total_expenses(self):
        return sum(self.expenses.values())


# ---------- Session State Setup ----------
if "tracker" not in st.session_state:
    st.session_state["tracker"] = BudgetTracker()

tracker: BudgetTracker = st.session_state["tracker"]

# ---------- UI ----------
st.set_page_config(page_title="Budget Tracker", layout="wide")
st.title("💰 Personal Budget Tracker (Python + Streamlit)")

# Top summary metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Income", f"{tracker.income:,.2f}")
with col2:
    st.metric("Total Expenses", f"{tracker.total_expenses():,.2f}")
with col3:
    st.metric("Balance", f"{tracker.view_balance():,.2f}")

if tracker.budget_limit > 0:
    st.info(f"Current Budget Limit: {tracker.budget_limit:,.2f}")
    if tracker.total_expenses() > tracker.budget_limit:
        st.error("⚠ Your expenses exceed the budget limit!")
    else:
        remaining = tracker.budget_limit - tracker.total_expenses()
        st.success(f"✅ You are within budget. Remaining: {remaining:,.2f}")

st.write("---")

# --------- Left: Inputs | Right: Reports ---------
input_col, report_col = st.columns([1, 2])

with input_col:
    st.subheader("Add / Update Data")

    # Add income
    with st.form("income_form"):
        income_amount = st.number_input(
            "Set Monthly Income",
            min_value=0.0,
            value=float(tracker.income),
            step=100.0,
        )
        income_submit = st.form_submit_button("Save Income")
        if income_submit:
            tracker.add_income(income_amount)
            st.success("Income updated.")

    # Add expense
    with st.form("expense_form"):
        category = st.text_input("Expense Category", placeholder="e.g., Food, Rent")
        expense_amount = st.number_input(
            "Expense Amount",
            min_value=0.0,
            step=50.0,
            format="%.2f",
        )
        expense_submit = st.form_submit_button("Add Expense")
        if expense_submit:
            if category.strip() == "":
                st.error("Category cannot be empty.")
            else:
                tracker.add_expense(category.strip(), expense_amount)
                st.success(f"Added {expense_amount:.2f} to '{category}'.")

    # Set budget limit
    with st.form("budget_form"):
        limit = st.number_input(
            "Set Budget Limit (Optional)",
            min_value=0.0,
            value=float(tracker.budget_limit),
            step=100.0,
        )
        budget_submit = st.form_submit_button("Save Budget Limit")
        if budget_submit:
            tracker.set_budget_limit(limit)
            st.success("Budget limit updated.")

    # Reset data
    if st.button("Reset All Data"):
        st.session_state["tracker"] = BudgetTracker()
        st.experimental_rerun()

with report_col:
    st.subheader("Expense Analysis")

    if tracker.expenses:
        # Category-wise table
        st.write("### Category-wise Expenses")
        expense_items = [
            {"Category": cat, "Amount": amt}
            for cat, amt in tracker.expenses.items()
        ]
        st.table(expense_items)

        # Chart
        st.write("### Expense Distribution")
        chart_data = {
            "Category": list(tracker.expenses.keys()),
            "Amount": list(tracker.expenses.values()),
        }
        import pandas as pd

        df = pd.DataFrame(chart_data)
        st.bar_chart(df.set_index("Category"))

    else:
        st.info("No expenses added yet. Start by adding some in the left panel.")