# Smart Expense Tracker

A Python-based, menu-driven personal finance application designed to help users record, categorize, analyze, and visualize their expenses, while also predicting future monthly spending using Machine Learning.

Developed as a **Python For Data Science (B25CS0102)** project at the School of Computer Science and Engineering, **REVA University, Bengaluru**.

---

## Project Description

Managing personal expenses manually can be time-consuming, error-prone, and lacks meaningful insights into spending habits. **Smart Expense Tracker** solves this by providing a simple, efficient command-line interface to log daily expenses into a structured CSV file. 

Beyond basic record-keeping, the application generates detailed statistical reports, visualizes category-wise spending using pie charts, and leverages a **Linear Regression** model to forecast expected expenses for the upcoming month based on historical data.

---

## Features

- **Add Expenses:** Log expenses with the month number (`1–12`), category (*Food, Travel, Shopping, Education, Entertainment, Health*, or *Others*), description, and amount.
- **CSV Data Storage:** Automatically saves and retrieves all expense records from `expenses.csv` using Pandas.
- **View Expense History:** Display all recorded transactions in a clean tabular format.
- **Statistical Reports:** Generate a summary report showing:
  - Total Expenses
  - Average Expense
  - Highest Single Expense
  - Category-wise Spending Breakdown
- **Data Visualization:** Generate a Matplotlib pie chart illustrating the percentage distribution of expenses across different categories.
- **AI Expense Prediction:** Uses Scikit-Learn's Linear Regression algorithm to analyze historical monthly totals (requires at least 2 months of data) and predict the next month's expected spending.

---

## Technologies Used

- **Language:** Python 3.x
- **Data Manipulation & Storage:** `pandas`
- **Data Visualization:** `matplotlib`
- **Machine Learning:** `scikit-learn` (Linear Regression)
- **Data Format:** CSV (`expenses.csv`)

---

## Project Structure

```text
Expense-tracker/
├── smart expense tracker.py        # Main Python application script
├── expenses.csv                    # CSV file storing expense records
├── Smart expense tracker report.pdf # Project report
├── Smart Expense Tracker.pdf       # Project presentation slides
└── README.md                       # Project documentation
```

---

## Execution Instructions

### 1. Prerequisites
Make sure you have **Python 3.x** installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com/ravichandra656788-debug/Expense-tracker.git
cd Expense-tracker
```

### 3. Install Required Dependencies
Install the required Python libraries using `pip`:
```bash
pip install pandas matplotlib scikit-learn
```

### 4. Ensure `expenses.csv` Exists
Make sure `expenses.csv` is present in the project directory with the following header row (if starting fresh):
```csv
Month,Category,Description,Amount
```

### 5. Run the Application
Execute the Python script from your terminal:
```bash
python "smart expense tracker.py"
```

---

## Usage Menu

Once the application is running, you will see the following interactive menu:

```text
===== SMART EXPENSE TRACKER =====
1. Add Expense
2. View Expenses
3. Generate Pie Chart
4. AI Prediction
5. Report
6. Exit
Enter Choice:
```

Select any option (`1–6`) by entering the corresponding number and following the on-screen prompts.

---

## Contributors

- **Ravichandra H** (R25EA188)
- **Praveen Kankali** (R25EA175)
- **Meraj** (R25EA138)
- **Nishanth S** (R25EA154)