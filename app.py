from flask import Flask, render_template, request, redirect
import json
import os
from datetime import datetime

app = Flask(__name__)

FILE_NAME = "expenses.json"

# Load expenses
def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

# Save expenses
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# Home route
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        amount = float(request.form["amount"])
        category = request.form["category"]

        # Add date
        expense = {
            "name": name,
            "amount": amount,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        expenses = load_expenses()
        expenses.append(expense)
        save_expenses(expenses)

        return redirect("/")

    expenses = load_expenses()

    # Total spending
    total = sum(exp["amount"] for exp in expenses)

    # Monthly summary
    monthly_summary = {}

    for exp in expenses:
        if "date" in exp:
            try:
                date_obj = datetime.strptime(exp["date"], "%Y-%m-%d")
                month_key = date_obj.strftime("%B %Y")

                if month_key in monthly_summary:
                    monthly_summary[month_key] += exp["amount"]
                else:
                    monthly_summary[month_key] = exp["amount"]
            except:
                pass  # skip invalid date formats

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        monthly_summary=monthly_summary
    )

# Delete expense
@app.route("/delete/<int:index>")
def delete(index):
    expenses = load_expenses()

    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)

    return redirect("/")

# Run app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)