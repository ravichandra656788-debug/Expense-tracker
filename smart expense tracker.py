import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

FILE_NAME = "expenses.csv"

# Add Expense
def add_expense():

    month = int(input("Enter Month Number (1-12): "))

    print("\nCategories:")
    print("1. Food")
    print("2. Travel")
    print("3. Shopping")
    print("4. Education")
    print("5. Entertainment")
    print("6. Health")

    category_choice = int(input("Select Category: "))

    categories = {
        1: "Food",
        2: "Travel",
        3: "Shopping",
        4: "Education",
        5: "Entertainment",
        6: "Health"
    }

    category = categories.get(category_choice, "Others")

    description = input("Enter Description: ")
    amount = float(input("Enter Amount: "))

    df = pd.read_csv(FILE_NAME)

    new_row = {
        "Month": month,
        "Category": category,
        "Description": description,
        "Amount": amount
    }

    df.loc[len(df)] = new_row

    df.to_csv(FILE_NAME, index=False)

    print("Expense Added Successfully!")

# View Expenses
def view_data():

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No Data Available")
    else:
        print("\n===== EXPENSE DATA =====")
        print(df)

# Pie Chart
def generate_chart():

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No Data Available")
        return

    category_total = df.groupby("Category")["Amount"].sum()

    plt.figure(figsize=(8, 6))

    plt.pie(
        category_total.values,
        labels=category_total.index,
        autopct="%1.1f%%"
    )

    plt.title("Expense Distribution by Category")

    plt.show()

# AI Prediction
def predict_next_month():

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No Data Available")
        return

    monthly = df.groupby("Month")["Amount"].sum()

    if len(monthly) < 2:
        print("Need at least 2 months of data")
        return

    X = monthly.index.values.reshape(-1, 1)
    y = monthly.values

    model = LinearRegression()
    model.fit(X, y)

    next_month = monthly.index.max() + 1

    prediction = model.predict([[next_month]])

    print("\n===== AI PREDICTION =====")
    print("Predicted Expense For Month",
          next_month,
          "=",
          round(prediction[0], 2))

# Report
def report():

    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No Data Available")
        return

    total = df["Amount"].sum()
    avg = df["Amount"].mean()
    highest = df["Amount"].max()

    print("\n===== REPORT =====")
    print("Total Expenses :", total)
    print("Average Expense :", round(avg, 2))
    print("Highest Expense :", highest)

    print("\nCategory Wise Spending:")
    print(df.groupby("Category")["Amount"].sum())

# Main Menu
print("Welcome to the Smart Expense Tracker!")
while True:

    print("\n===== SMART EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Generate Pie Chart")
    print("4. AI Prediction")
    print("5. Report")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_expense()

    elif choice == 2:
        view_data()

    elif choice == 3:
        generate_chart()

    elif choice == 4:
        predict_next_month()

    elif choice == 5:
        report()

    elif choice == 6:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
