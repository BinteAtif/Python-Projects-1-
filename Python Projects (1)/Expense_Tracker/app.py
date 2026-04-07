from expenses_db import insert_expense, get_all_expenses, delete_expense
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        title = request.form["title"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        date = request.form["date"]
        insert_expense(title, amount, category, date)
        return redirect(url_for("view_expenses"))
    return render_template("add_expense.html")

@app.route("/view")
def view_expenses():
    expenses = get_all_expenses()
    return render_template("view_expenses.html", expenses=expenses)

@app.route("/delete/<int:expense_id>")
def delete_expense_route(expense_id):
    delete_expense(expense_id)
    return redirect(url_for("view_expenses"))

@app.route("/")
def home():
    return redirect(url_for("add_expense"))



# Run the app
if __name__ == "__main__":
    app.run(debug=True)

