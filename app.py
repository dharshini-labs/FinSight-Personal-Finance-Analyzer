from io import BytesIO
import streamlit as st
import pandas as pd
st.set_page_config(
    page_title="FinSight | Personal Finance Analyzer",
    page_icon="💰",
    layout="wide"
)
st.title("FinSight")
st.subheader("Personal Finance Analyzer")
st.caption("Explore income, expenses, and monthly cash flow.")
@st.cache_data
def load_data():
    df = pd.read_excel("Data/Personal finance.xlsx")
    df.columns = df.columns.str.strip()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Category"] = df["Category"].astype(str).str.strip()
    df["Transaction Type"] = (
        df["Transaction Type"].astype(str).str.strip().str.lower()
    )
    df = df.dropna(subset=["Date", "Amount"])
    df = df[df["Category"] != "Credit Card Payment"]
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    return df
df = load_data()
st.sidebar.header("Filters")
months = sorted(df["Month"].unique())
selected_months = st.sidebar.multiselect(
    "Select month(s)",
    months,
    default=months
)
categories = sorted(df["Category"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Select categories",
    categories,
    default=categories
)
transaction_type = st.sidebar.selectbox(
    "Transaction type",
    ["All", "Income", "Expenses"]
)
search_term = st.sidebar.text_input(
    "Search transactions",
    placeholder="e.g. Amazon, rent..."
)
filtered_df = df[
    df["Month"].isin(selected_months)
    & df["Category"].isin(selected_categories)
]
if transaction_type == "Income":
    filtered_df = filtered_df[
        filtered_df["Transaction Type"] == "credit"
    ]
elif transaction_type == "Expenses":
    filtered_df = filtered_df[
        filtered_df["Transaction Type"] == "debit"
    ]
if search_term:
    filtered_df = filtered_df[
        filtered_df["Description"].astype(str).str.contains(
            search_term,
            case=False,
            na=False
        )
    ]
income = filtered_df.loc[
    filtered_df["Transaction Type"] == "credit", "Amount"
].sum()
expenses = filtered_df.loc[
    filtered_df["Transaction Type"] == "debit", "Amount"
].sum()
net_cash_flow = income - expenses
if income > 0:
    savings_rate = (net_cash_flow / income) * 100
else:
    savings_rate = None
st.sidebar.divider()
st.sidebar.subheader("Expense Budget")
budget = st.sidebar.number_input(
    "Budget for selected filters",
    min_value=0.0,
    value=5000.0,
    step=500.0
)
col1, col2, col3 = st.columns(3)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Income", f"${income:,.2f}")
col2.metric("Total Expenses", f"${expenses:,.2f}")
col3.metric("Net Cash Flow", f"${net_cash_flow:,.2f}")
if savings_rate is not None:
    col4.metric("Savings Rate", f"{savings_rate:.1f}%")
else:
    col4.metric("Savings Rate", "N/A")
col1.metric("Total Income", f"${income:,.2f}")
col2.metric("Total Expenses", f"${expenses:,.2f}")
col3.metric("Net Cash Flow", f"${net_cash_flow:,.2f}")
st.divider()
# Budget vs Actual
st.subheader("Budget vs Actual")

remaining_budget = budget - expenses

budget_col1, budget_col2 = st.columns(2)

budget_col1.metric(
    "Expense Budget",
    f"${budget:,.2f}"
)

budget_col2.metric(
    "Budget Remaining",
    f"${remaining_budget:,.2f}",
    delta=f"${remaining_budget:,.2f}"
)
if budget > 0:
    budget_used = expenses / budget
    st.progress(min(budget_used, 1.0))
    if expenses > budget:
        st.warning(f"You are ${expenses - budget:,.2f} over budget.")
    else:
        st.success(f"You have ${remaining_budget:,.2f} remaining.")
else:
    st.info("Enter a budget greater than zero to track spending.")
st.subheader("Monthly Income vs Expenses")
monthly = (
    filtered_df.groupby(["Month", "Transaction Type"])["Amount"]
    .sum()
    .unstack(fill_value=0)
)
for column in ["credit", "debit"]:
    if column not in monthly.columns:
        monthly[column] = 0
monthly = monthly.rename(
    columns={"credit": "Income", "debit": "Expenses"}
)
st.bar_chart(monthly[["Income", "Expenses"]])
st.subheader("Monthly Net Cash Flow")
monthly["Net Cash Flow"] = monthly["Income"] - monthly["Expenses"]
st.line_chart(monthly["Net Cash Flow"])
st.subheader("Expenses by Category")
category_expenses = (
    filtered_df[filtered_df["Transaction Type"] == "debit"]
    .groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)
st.bar_chart(category_expenses)
st.divider()
st.subheader("FinSight Insights")
if not filtered_df.empty:
    monthly_cash_flow = (
        filtered_df.groupby(["Month", "Transaction Type"])["Amount"]
        .sum()
        .unstack(fill_value=0)
    )
    for column in ["credit", "debit"]:
        if column not in monthly_cash_flow.columns:
            monthly_cash_flow[column] = 0
    monthly_cash_flow["Net Cash Flow"] = (
        monthly_cash_flow["credit"] - monthly_cash_flow["debit"]
    )
    best_month = monthly_cash_flow["Net Cash Flow"].idxmax()
    lowest_month = monthly_cash_flow["Net Cash Flow"].idxmin()
    best_value = monthly_cash_flow.loc[best_month, "Net Cash Flow"]
    lowest_value = monthly_cash_flow.loc[lowest_month, "Net Cash Flow"]
    if not category_expenses.empty:
        top_category = category_expenses.idxmax()
        top_category_amount = category_expenses.max()
    else:
        top_category = "No expense data"
        top_category_amount = 0
    insight_col1, insight_col2, insight_col3 = st.columns(3)
    insight_col1.metric(
        "Best Cash-Flow Month",
        best_month,
        f"${best_value:,.2f}"
    )
    insight_col2.metric(
        "Lowest Cash-Flow Month",
        lowest_month,
        f"${lowest_value:,.2f}"
    )
    insight_col3.metric(
        "Top Expense Category",
        top_category,
        f"${top_category_amount:,.2f}"
    )
    st.caption(
        "Insights are based on the transactions and filters currently selected."
    )
else:
    st.info("No transactions match the selected filters.")
st.subheader("Transactions")
if not filtered_df.empty:
    st.dataframe(
        filtered_df.sort_values("Date", ascending=False),
        use_container_width=True
    )
else:
    st.info("No transactions match the selected filters.")
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download filtered transactions as CSV",
    data=csv,
    file_name="finsight_filtered_transactions.csv",
    mime="text/csv"
)
excel_buffer = BytesIO()
monthly_report = (
    filtered_df.groupby(["Month", "Transaction Type"])["Amount"]
    .sum()
    .unstack(fill_value=0)
)
for column in ["credit", "debit"]:
    if column not in monthly_report.columns:
        monthly_report[column] = 0
monthly_report = monthly_report.rename(
    columns={
        "credit": "Income",
        "debit": "Expenses"
    }
)
monthly_report["Net Cash Flow"] = (
    monthly_report["Income"] - monthly_report["Expenses"]
)
category_report = (
    filtered_df[filtered_df["Transaction Type"] == "debit"]
    .groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
summary_report = pd.DataFrame({
    "Metric": ["Total Income", "Total Expenses", "Net Cash Flow"],
    "Amount": [income, expenses, net_cash_flow]
})
with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
    summary_report.to_excel(
        writer, sheet_name="Summary", index=False
    )
    monthly_report.to_excel(
        writer, sheet_name="Monthly Summary"
    )
    category_report.to_excel(
        writer, sheet_name="Category Expenses", index=False
    )
    filtered_df.to_excel(
        writer, sheet_name="Transactions", index=False
    )
st.download_button(
    label="Download FinSight Excel Report",
    data=excel_buffer.getvalue(),
    file_name="FinSight_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)