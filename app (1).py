import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide",
)

if "transactions" not in st.session_state:
    st.session_state.transactions = []

EXPENSE_CATEGORIES = [
    "Food", "Travel", "Shopping", "Bills",
    "Education", "Medical", "Others",
]

st.sidebar.title("💰 Expense Tracker")
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Navigate",
    ["🏠 Home", "➕ Add Transaction", "📋 View Transactions", "📊 Summary"],
)

# ── HOME ──────────────────────────────────────────────────────────────────────
if page == "🏠 Home":
    st.title("💰 Personal Expense Tracker")
    st.markdown("### A Streamlit-Based Web Application")
    st.markdown("---")
    st.markdown("""
Welcome to your **Personal Expense Tracker** — a simple, beginner-friendly
app that helps you stay on top of your finances.

#### What this app lets you do
- 📥 **Record income** from any source (salary, freelance, gifts, etc.)
- 📤 **Log expenses** by category (food, travel, bills, and more)
- 📋 **View your full transaction history** in one clean table
- 📊 **See a summary** of total income, total expenses, and your balance
- 🏷️ **Understand category-wise spending** at a glance

#### How to use it
Use the **sidebar** on the left to navigate between pages:

| Page | Purpose |
|------|---------|
| 🏠 Home | You are here |
| ➕ Add Transaction | Add income or expense entries |
| 📋 View Transactions | See all recorded transactions |
| 📊 Summary | View totals and category breakdown |
    """)
    st.info("👈 Use the sidebar to get started!", icon="ℹ️")

# ── ADD TRANSACTION ───────────────────────────────────────────────────────────
elif page == "➕ Add Transaction":
    st.title("➕ Add Transaction")
    st.markdown("---")

    txn_type = st.radio("Transaction Type", ["Income", "Expense"], horizontal=True)

    with st.form("transaction_form", clear_on_submit=True):
        col1, col2 = st.columns(2)

        with col1:
            if txn_type == "Income":
                category = st.text_input("Income Source", placeholder="e.g. Salary, Freelance")
            else:
                category = st.selectbox("Expense Category", EXPENSE_CATEGORIES)
            amount = st.number_input("Amount (₹)", min_value=0.01, step=0.01, format="%.2f")

        with col2:
            txn_date = st.date_input("Date", value=date.today())
            description = st.text_area("Description", placeholder="Optional notes…", height=100)

        submitted = st.form_submit_button("✅ Add Transaction", use_container_width=True)

    if submitted:
        if not str(category).strip():
            st.error("Please enter an income source or select a category.")
        else:
            st.session_state.transactions.append({
                "type":        txn_type,
                "category":    str(category).strip(),
                "amount":      round(amount, 2),
                "date":        txn_date.strftime("%d-%m-%Y"),
                "description": description.strip(),
            })
            st.success(f"✅ {txn_type} of ₹{amount:,.2f} ({category}) added successfully!")

# ── VIEW TRANSACTIONS ─────────────────────────────────────────────────────────
elif page == "📋 View Transactions":
    st.title("📋 Transaction History")
    st.markdown("---")

    if not st.session_state.transactions:
        st.warning("No transactions recorded yet. Go to **➕ Add Transaction** to add some.")
    else:
        df = pd.DataFrame(st.session_state.transactions)
        df.columns = ["Type", "Category / Source", "Amount (₹)", "Date", "Description"]
        df.index = range(1, len(df) + 1)

        col1, col2 = st.columns(2)
        with col1:
            filter_type = st.selectbox("Filter by Type", ["All", "Income", "Expense"])
        with col2:
            all_cats = ["All"] + sorted(df["Category / Source"].unique().tolist())
            filter_cat = st.selectbox("Filter by Category / Source", all_cats)

        filtered = df.copy()
        if filter_type != "All":
            filtered = filtered[filtered["Type"] == filter_type]
        if filter_cat != "All":
            filtered = filtered[filtered["Category / Source"] == filter_cat]

        st.markdown(f"**{len(filtered)} record(s) found**")

        def highlight_type(row):
            color = "#d4edda" if row["Type"] == "Income" else "#f8d7da"
            return [f"background-color: {color}"] * len(row)

        st.dataframe(
            filtered.style.apply(highlight_type, axis=1),
            use_container_width=True,
        )

        st.markdown("---")
        if st.button("🗑️ Clear All Transactions", type="secondary"):
            st.session_state.transactions = []
            st.rerun()

# ── SUMMARY ───────────────────────────────────────────────────────────────────
elif page == "📊 Summary":
    st.title("📊 Financial Summary")
    st.markdown("---")

    if not st.session_state.transactions:
        st.warning("No transactions recorded yet. Go to **➕ Add Transaction** to add some.")
    else:
        df = pd.DataFrame(st.session_state.transactions)

        total_income  = df[df["type"] == "Income"]["amount"].sum()
        total_expense = df[df["type"] == "Expense"]["amount"].sum()
        balance       = total_income - total_expense

        c1, c2, c3 = st.columns(3)
        c1.metric("💵 Total Income",   f"₹{total_income:,.2f}")
        c2.metric("💸 Total Expenses", f"₹{total_expense:,.2f}")
        c3.metric(
            "🏦 Balance",
            f"₹{balance:,.2f}",
            delta="Surplus" if balance >= 0 else "Deficit",
            delta_color="normal" if balance >= 0 else "inverse",
        )

        st.markdown("---")

        # Category-wise expense summary
        st.subheader("🏷️ Category-wise Expense Summary")
        expense_df = df[df["type"] == "Expense"]
        if expense_df.empty:
            st.info("No expense records yet.")
        else:
            cat_summary = (
                expense_df.groupby("category")["amount"]
                .sum()
                .reset_index()
                .rename(columns={"category": "Category", "amount": "Total Spent (₹)"})
                .sort_values("Total Spent (₹)", ascending=False)
                .reset_index(drop=True)
            )
            cat_summary.index = range(1, len(cat_summary) + 1)

            st.bar_chart(cat_summary.set_index("Category"))

            cat_summary["Total Spent (₹)"] = cat_summary["Total Spent (₹)"].map(
                lambda x: f"₹{x:,.2f}"
            )
            st.dataframe(cat_summary, use_container_width=True)

        st.markdown("---")

        # Income source summary
        st.subheader("📥 Income Source Summary")
        income_df = df[df["type"] == "Income"]
        if income_df.empty:
            st.info("No income records yet.")
        else:
            inc_summary = (
                income_df.groupby("category")["amount"]
                .sum()
                .reset_index()
                .rename(columns={"category": "Source", "amount": "Total Received (₹)"})
                .sort_values("Total Received (₹)", ascending=False)
                .reset_index(drop=True)
            )
            inc_summary.index = range(1, len(inc_summary) + 1)
            inc_summary["Total Received (₹)"] = inc_summary["Total Received (₹)"].map(
                lambda x: f"₹{x:,.2f}"
            )
            st.dataframe(inc_summary, use_container_width=True)
