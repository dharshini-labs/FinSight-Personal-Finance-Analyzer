# FinSight – Personal Finance Analyzer

FinSight is a Python-based personal finance analysis dashboard that helps users explore transaction data, understand spending patterns, and monitor cash flow through interactive visualizations and financial insights.

## Features

- Interactive dashboard built with Streamlit
- Income, expense, net cash flow, and savings-rate summaries
- Monthly income and expense visualization
- Expense breakdown by category
- Best and lowest cash-flow month insights
- Budget tracking for selected months and categories
- Transaction search and filtering
- Download filtered transactions as CSV
- Export a multi-sheet Excel report

## Technologies Used

- Python
- Pandas
- Streamlit
- Matplotlib
- Excel / CSV

## Project Structure

```text
FinSight/
├── app.py
├── main.py
├── Data/
│   └── Personal finance.xlsx
├── outputs/
├── README.md
└── requirements.txt
```

## Setup and Run

1. Install Python.
2. Install the required packages:

   ```bash
   python -m pip install streamlit pandas openpyxl matplotlib
   ```

3. Place the transaction dataset at `Data/Personal finance.xlsx`.
4. Run the dashboard:

   ```bash
   python -m streamlit run app.py
   ```

5. Open the local URL displayed in the terminal.

## Data Note

The current analysis excludes transactions categorized as `Credit Card Payment` to reduce possible double-counting of transfers. The resulting totals are filtered transaction totals and should not be treated as verified bank balances or actual savings.

## Future Improvements

- Add user-defined budgets by category
- Add transaction entry and editing
- Improve the dashboard design
- Add predictive spending analysis
- Support multiple datasets and currencies
## Dashboard Preview

![FinSight Dashboard](finsight_dashboard.png)