import pandas as pd
file_path = "Data/Personal finance.xlsx"
df = pd.read_excel(file_path)
print("\n--- FIRST FIVE TRANSACTIONS ---")
print(df.head())
print("\n--- DATASET SHAPE ---")
print(df.shape)
print("\n--- DATASET INFORMATION ---")
df.info()
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())
print("\n--- DATA CLEANING ---")
df.columns = df.columns.str.strip()
text_columns = [
    "Description",
    "Transaction Type",
    "Category",
    "Account Name",
    "Month"
]
for column in text_columns:
    df[column] = df[column].str.strip()
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
print("\nInvalid dates:", df["Date"].isna().sum())
print("Invalid amounts:", df["Amount"].isna().sum())
print("\n--- TRANSACTION TYPES ---")
print(df["Transaction Type"].value_counts())
print("\n--- TRANSACTION CATEGORIES ---")
print(df["Category"].value_counts())
print("\n--- ACCOUNT TYPES ---")
print(df["Account Name"].value_counts())
print("\n--- DATE RANGE ---")
print("Start date:", df["Date"].min())
print("End date:", df["Date"].max())
print("\n--- AMOUNT VALIDATION ---")
print("Negative amounts:", (df["Amount"] < 0).sum())
print("Zero amounts:", (df["Amount"] == 0).sum())
print("\nData cleaning and preparation completed.")
print("\n--- FINANCIAL SUMMARY ---")
transactions = df[df["Category"] != "Credit Card Payment"]
income = transactions[transactions["Transaction Type"] == "credit"]
expenses = transactions[transactions["Transaction Type"] == "debit"]
total_income = income["Amount"].sum()
total_expenses = expenses["Amount"].sum()
net_cash_flow = total_income - total_expenses
average_income = income["Amount"].mean()
average_expense = expenses["Amount"].mean()
print(f"Total Income: ${total_income:,.2f}")
print(f"Total Expenses: ${total_expenses:,.2f}")
print(f"Net Cash Flow: ${net_cash_flow:,.2f}")
print(f"Average Income Transaction: ${average_income:,.2f}")
print(f"Average Expense Transaction: ${average_expense:,.2f}")
print(f"Total Income Transactions: {len(income)}")
print(f"Total Expense Transactions: {len(expenses)}")
print("\n--- MONTHLY FINANCIAL ANALYSIS ---")
monthly_income = income.groupby("Month")["Amount"].sum()
monthly_expenses = expenses.groupby("Month")["Amount"].sum()
monthly_summary = pd.DataFrame({
    "Income": monthly_income,
    "Expenses": monthly_expenses
}).fillna(0)
monthly_summary["Net Cash Flow"] = (
    monthly_summary["Income"] - monthly_summary["Expenses"]
)
print(monthly_summary)
monthly_summary.to_csv(
    "outputs/monthly_financial_summary.csv"
)
print("\nMonthly financial summary saved successfully.")
import matplotlib.pyplot as plt
plt.figure(figsize=(12, 6))
plt.plot(
    monthly_summary.index,
    monthly_summary["Income"],
    marker="o",
    label="Income"
)
plt.plot(
    monthly_summary.index,
    monthly_summary["Expenses"],
    marker="o",
    label="Expenses"
)
plt.title("Monthly Income vs Expenses")
plt.xlabel("Month")
plt.ylabel("Amount ($)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/monthly_income_vs_expenses.png")
plt.show()
import matplotlib.pyplot as plt
category_expenses = (
    expenses.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)
category_expenses.plot(
    kind="bar",
    figsize=(14, 6)
)
plt.title("Total Expenses by Category")
plt.xlabel("Category")
plt.ylabel("Total Amount ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("outputs/expenses_by_category.png")
plt.show()
print("Category-wise expense chart saved successfully.")
credit_card_payments = df[
    df["Category"] == "Credit Card Payment"
]
print("\n--- CREDIT CARD PAYMENT DETAILS ---")
print(
    credit_card_payments[
        ["Date", "Description", "Amount", "Transaction Type", "Account Name"]
    ].head(20).to_string(index=False)
)
print("\n--- CREDIT CARD PAYMENT TOTALS BY TRANSACTION TYPE ---")
print(
    credit_card_payments.groupby("Transaction Type")["Amount"]
    .agg(["count", "sum"])
)
plt.figure(figsize=(12, 6))
plt.bar(
    monthly_summary.index,
    monthly_summary["Net Cash Flow"]
)
plt.axhline(y=0, color="black", linewidth=1)
plt.title("Monthly Net Cash Flow")
plt.xlabel("Month")
plt.ylabel("Net Cash Flow ($)")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("outputs/monthly_net_cash_flow.png")
plt.show()
print("Monthly net cash flow chart saved successfully.")
category_expenses = (
    expenses.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)
top_category = category_expenses.idxmax()
top_category_amount = category_expenses.max()
best_month = monthly_summary["Net Cash Flow"].idxmax()
best_cash_flow = monthly_summary["Net Cash Flow"].max()
lowest_month = monthly_summary["Net Cash Flow"].idxmin()
lowest_cash_flow = monthly_summary["Net Cash Flow"].min()
report = f"""
FINSIGHT - FINANCIAL INSIGHTS REPORT
===================================
Total Income (filtered): ${total_income:,.2f}
Total Expenses (filtered): ${total_expenses:,.2f}
Net Cash Flow (filtered): ${net_cash_flow:,.2f}
Highest Net Cash Flow:
{best_month}: ${best_cash_flow:,.2f}
Lowest Net Cash Flow:
{lowest_month}: ${lowest_cash_flow:,.2f}
Largest Expense Category:
{top_category}: ${top_category_amount:,.2f}
Note:
These totals exclude transactions categorized as Credit Card Payment.
They are filtered transaction totals, not confirmed personal savings.
"""
with open("outputs/insights_report.txt", "w", encoding="utf-8") as file:
    file.write(report)
print("\n" + report)
print("Insights report saved successfully.")