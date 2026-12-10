import streamlit as st
import pandas as pd
from datetime import datetime

from Yusuf.load_data_from_file import load_data_from_file
from Yusuf.save_data_and_print import save_data_and_print

from Mohannad.add_expense import add_expense
from Mohannad.add_income import add_income
from Mohannad.update_transaction import update_transaction
from Mohannad.delete_transaction import delete_transaction
from Mohannad.search_by_category import search_by_category

from Abdelrahman.calculate_total_income import calculate_total_income
from Abdelrahman.calculate_total_expenses import calculate_total_expenses
from Abdelrahman.calculate_remaining_budget import calculate_remaining_budget
from Abdelrahman.calculate_category_totals import calculate_category_totals
from Abdelrahman.compare_category_expenses import compare_category_expenses

FILENAME = "transactions.csv"

st.set_page_config(
    page_title="Code Of War | Smart Expense Tracker",
    page_icon="💰",
    layout="wide",
)

if "transactions" not in st.session_state:
    st.session_state.transactions = load_data_from_file(FILENAME)

transactions = st.session_state.transactions


def get_next_id():
    return max([t["id"] for t in transactions], default=0) + 1


# Header
st.title("💰 Code Of War — Smart Expense Tracker")
st.caption("CSAI 101 Team Project | Integrated Web Dashboard")
st.divider()

# Top Summary Metrics (Abdelrahman's Module)
total_income = calculate_total_income(transactions)
total_expenses = calculate_total_expenses(transactions)
remaining_budget = calculate_remaining_budget(transactions)

col1, col2, col3 = st.columns(3)
col1.metric("Total Income", f"{total_income:,.2f} EGP")
col2.metric("Total Expenses", f"{total_expenses:,.2f} EGP")
col3.metric("Remaining Budget", f"{remaining_budget:,.2f} EGP")

st.divider()

# Sidebar: Transaction Actions (Mohannad's Module)
with st.sidebar:
    st.header("Manage Transactions")
    action_tab = st.radio(
        "Choose Operation:",
        ["➕ Add Expense", "💵 Add Income", "✏️ Update Transaction", "🗑️ Delete Transaction"],
    )

    if action_tab == "➕ Add Expense":
        with st.form("add_expense_form", clear_on_submit=True):
            exp_amount = st.number_input("Expense Amount", min_value=0.01, step=10.0)
            exp_category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Other"])
            exp_date = st.date_input("Date", value=datetime.today())
            submitted = st.form_submit_button("Add Expense", use_container_width=True)
            if submitted:
                date_str = exp_date.strftime("%Y-%m-%d")
                if add_expense(transactions, exp_amount, exp_category, date_str, get_next_id()):
                    save_data_and_print(transactions, FILENAME)
                    st.success("Expense added & saved!")
                    st.rerun()
                else:
                    st.error("Failed to add expense.")

    elif action_tab == "💵 Add Income":
        with st.form("add_income_form", clear_on_submit=True):
            inc_amount = st.number_input("Income Amount", min_value=0.01, step=50.0)
            inc_source = st.text_input("Income Source (e.g., Salary, Bonus)")
            inc_date = st.date_input("Date", value=datetime.today())
            submitted = st.form_submit_button("Add Income", use_container_width=True)
            if submitted:
                if not inc_source.strip():
                    st.error("Please enter an income source.")
                else:
                    date_str = inc_date.strftime("%Y-%m-%d")
                    if add_income(transactions, inc_amount, inc_source.strip(), date_str, get_next_id()):
                        save_data_and_print(transactions, FILENAME)
                        st.success("Income added & saved!")
                        st.rerun()

    elif action_tab == "✏️ Update Transaction":
        if not transactions:
            st.info("No transactions available to update.")
        else:
            tx_ids = [t["id"] for t in transactions]
            selected_id = st.selectbox("Select Transaction ID", tx_ids)
            current_tx = next((t for t in transactions if t["id"] == selected_id), None)

            with st.form("update_tx_form"):
                new_amount = st.number_input(
                    "New Amount", min_value=0.01, value=float(current_tx["amount"]), step=10.0
                )
                new_cat = None
                if current_tx["type"] == "expense":
                    cats = ["Food", "Transport", "Shopping", "Other"]
                    default_idx = cats.index(current_tx["category"]) if current_tx["category"] in cats else 0
                    new_cat = st.selectbox("New Category", cats, index=default_idx)
                new_date = st.date_input(
                    "New Date", value=datetime.strptime(current_tx["date"], "%Y-%m-%d")
                )
                submitted = st.form_submit_button("Update Transaction", use_container_width=True)
                if submitted:
                    date_str = new_date.strftime("%Y-%m-%d")
                    if update_transaction(transactions, selected_id, new_amount, new_cat, date_str):
                        save_data_and_print(transactions, FILENAME)
                        st.success(f"Transaction #{selected_id} updated!")
                        st.rerun()
                    else:
                        st.error("Update failed.")

    elif action_tab == "🗑️ Delete Transaction":
        if not transactions:
            st.info("No transactions available to delete.")
        else:
            tx_ids = [t["id"] for t in transactions]
            del_id = st.selectbox("Select Transaction ID to Delete", tx_ids)
            if st.button("Delete Transaction", type="primary", use_container_width=True):
                if delete_transaction(transactions, del_id):
                    save_data_and_print(transactions, FILENAME)
                    st.success(f"Transaction #{del_id} deleted!")
                    st.rerun()
                else:
                    st.error("Transaction not found.")

# Main Tabs: Records Table, Analytics & System Controls
tab_records, tab_analytics, tab_system = st.tabs(
    ["📋 Transactions Log", "📊 Financial Analytics", "⚙️ File & System Controls"]
)

with tab_records:
    filter_col1, _ = st.columns([1, 2])
    with filter_col1:
        filter_cat = st.selectbox(
            "Filter Expenses by Category (Mohannad's Search Module):",
            ["All", "Food", "Transport", "Shopping", "Other"],
        )

    if filter_cat == "All":
        display_data = transactions
    else:
        display_data = search_by_category(transactions, filter_cat)

    if not display_data:
        st.info("No transactions to display.")
    else:
        df = pd.DataFrame(display_data)
        df.columns = ["ID", "Type", "Amount", "Category / Source", "Date"]
        df["Type"] = df["Type"].str.capitalize()
        st.dataframe(df, use_container_width=True, hide_index=True)

with tab_analytics:
    st.subheader("Expenses Breakdown by Category")
    cat_totals = calculate_category_totals(transactions)
    if not cat_totals:
        st.info("Add some expenses first to view category analytics.")
    else:
        chart_col, report_col = st.columns([1.4, 1])
        with chart_col:
            cat_df = pd.DataFrame(
                list(cat_totals.items()), columns=["Category", "Total Spent"]
            ).set_index("Category")
            st.bar_chart(cat_df)
        with report_col:
            st.markdown("**Category Totals:**")
            for cat, val in cat_totals.items():
                st.write(f"- **{cat}:** {val:,.2f} EGP")
            st.markdown("**Category Comparison:**")
            st.code(compare_category_expenses(transactions))

with tab_system:
    st.subheader("Data Persistence & System Reset (Yusuf's Module)")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("💾 Save & Sync to CSV File", use_container_width=True):
            save_data_and_print(transactions, FILENAME)
            st.success(f"All records saved to '{FILENAME}'.")

        if transactions:
            csv_content = "id,type,amount,category,date\n" + "\n".join(
                f"{t['id']},{t['type']},{t['amount']},{t['category']},{t['date']}"
                for t in transactions
            )
            st.download_button(
                label="⬇️ Download transactions.csv",
                data=csv_content,
                file_name="transactions.csv",
                mime="text/csv",
                use_container_width=True,
            )

    with c2:
        confirm_reset = st.checkbox("I confirm I want to permanently delete all system data")
        if st.button("🚨 Reset All System Data", type="primary", disabled=not confirm_reset, use_container_width=True):
            transactions.clear()
            with open(FILENAME, "w", encoding="utf-8") as f:
                f.write("")
            st.warning("System data has been reset.")
            st.rerun()
