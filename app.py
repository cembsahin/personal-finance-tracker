"""
Personal Finance Tracker
========================
A Flask web app for tracking income and expenses.

Run with:
    python app.py
"""

import sqlite3
import os
from flask import Flask, render_template, request, redirect, url_for


# ── App setup ──
app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(__file__), "database", "finance.db")

# Categories for the dropdown menu
CATEGORIES = [
    "Food & Dining",
    "Housing & Rent",
    "Transportation",
    "Entertainment",
    "Shopping",
    "Utilities",
    "Healthcare",
    "Salary",
    "Freelance",
    "Other",
]


# ── Database helper ──
def get_db():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # So we can access columns by name
    return conn


# ── Routes ──
@app.route("/")
def index():
    """Dashboard: show all transactions and a summary."""
    conn = get_db()

    # Get all transactions, newest first
    transactions = conn.execute(
        "SELECT * FROM transactions ORDER BY date DESC"
    ).fetchall()

    # Calculate totals
    income = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE type = 'income'"
    ).fetchone()[0]

    expenses = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE type = 'expense'"
    ).fetchone()[0]

    balance = income - expenses

    # Get spending by category (for the chart)
    category_spending = conn.execute(
        "SELECT category, SUM(amount) as total FROM transactions "
        "WHERE type = 'expense' GROUP BY category ORDER BY total DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        transactions=transactions,
        income=income,
        expenses=expenses,
        balance=balance,
        category_spending=category_spending,
    )


@app.route("/add", methods=["GET", "POST"])
def add_transaction():
    """Show the add transaction form and handle submissions."""
    if request.method == "POST":
        # Get data from the form
        date = request.form["date"]
        description = request.form["description"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        trans_type = request.form["type"]

        # Save to database
        conn = get_db()
        conn.execute(
            "INSERT INTO transactions (date, description, amount, category, type) "
            "VALUES (?, ?, ?, ?, ?)",
            (date, description, amount, category, trans_type),
        )
        conn.commit()
        conn.close()

        # Redirect back to the dashboard
        return redirect(url_for("index"))

    # GET request: show the form
    return render_template("add.html", categories=CATEGORIES)


@app.route("/delete/<int:transaction_id>")
def delete_transaction(transaction_id):
    """Delete a transaction by its ID."""
    conn = get_db()
    conn.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# ── Run the app ──
if __name__ == "__main__":
    app.run(debug=True)
