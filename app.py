# date, categories,amount,description
import csv
from datetime import datetime
import pandas as pd 
import matplotlib.pyplot as plt

def log_expense(date, category, amount, description):
    with open('expenses.csv', 'a', newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
        
    # example 
# log_expense(datetime.now().strftime("%Y-%m-%d"), "food", 420.00, "lunch at cafe")
# print("Expense logeed")

def load_expenses():
    return pd.read_csv("expenses.csv", names =["Date", "Category", "Amount", "Description"])
    
def summarize_expenses(df):
    summary = df.groupby("Category")["Amount"].sum()
    print("\n Expense summary:")
    print(summary)
    
# df = load_expenses()
# summarize_expenses(df)
# visualizing  expenses with graphs
def plot_expenses_by_category(df):
    summary = df.groupby("Category")["Amount"].sum()
    summary.plot(kind="pie", autopct="%1.1f%%", figsize=(8,8), title="Expenses by Category")
    plt.ylabel("")
    plt.show()
    
# plot_expenses_by_category(df)

def plot_monthly_tends(df):
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M")
    monthly_summary = df.groupby("Month")["Amount"].sum()
    monthly_summary.plot(kind="bar", figsize=(10, 6), title="Monthly Expense Trends")
    plt.xlabel("Month")
    plt.ylabel("Total Expense")
    plt.xticks(rotation=45)
    plt.show()
    
# plot_monthly_tends(df)

def main():
    print("Welcome to the Expenses tracker!")
    while True:
        print("\nOpetions:")
        print("1. Log an Expense")
        print("2. view expense summary")
        print("3. plot expenses by category")
        print("4.plot monthely trends")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        if choice == "1":
            date = input("Enter date")
            category = input("Enter  category: ")
            amount = float(input("Enter amount: "))
            description = input("Enter description: ")
            log_expense(date, category, amount, description)
            print("Expense logged successfully")
        elif choice == "2":
            df = load_expenses()
            summarize_expenses(df)
        elif choice == "3":
            df = load_expenses()
            plot_expenses_by_category(df)
        elif choice == "4":
            df = load_expenses()
            plot_monthly_tends(df)
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Inavlid choice. please try again.")
            
if __name__ == "__main__":
    main()
    
# add functinality to read and delete expenses