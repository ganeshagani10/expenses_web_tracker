from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

FILE_NAME = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        amount = float(request.form["amount"])
        category = request.form["category"]

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses = load_expenses()
        expenses.append(expense)
        save_expenses(expenses)

        return redirect("/")

    expenses = load_expenses()
    total = sum(exp["amount"] for exp in expenses)

    return render_template("index.html", expenses=expenses, total=total)

@app.route("/delete/<int:index>")
def delete(index):
    expenses = load_expenses()

    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
