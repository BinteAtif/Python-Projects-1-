import csv
from datetime import datetime

def add_expense(amount, category):
    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().strftime("%Y-%m-%d"), amount, category])

def view_expenses():
    with open("expenses.csv", "r") as file:
        for row in csv.reader(file):
            print(row)

# Example
add_expense(50, "Food")
add_expense(100, "Transport")
add_expense(500, "Bills")
view_expenses()
