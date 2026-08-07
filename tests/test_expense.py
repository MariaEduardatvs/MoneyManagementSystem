#Testing Expense Screen
import pytest
import tkinter as tk
from unittest.mock import patch

from GUI.expense_screen import ExpenseScreen

# -----------------------------
# Fixture - Create Expense App
# -----------------------------

@pytest.fixture
def expense_app():
    app = ExpenseScreen()
    yield app

    #Close tkinter after each test
    app.window.destroy()

# -----------------------------
# Test Adding Expense
# -----------------------------
def test_add_expense(expense_app):
    app = expense_app

    # Enter expense details
    app.name_entry.insert(0, "Food")
    app.amount_entry.insert(0, "25")
    app.category_entry.insert(0, "Groceries")
    app.add_expense()

    # Check expense stored
    assert len(app.expenses) == 1
    assert app.expenses[0] == [
        "Food",
        "25",
        "Groceries"
    ]

# -----------------------------
# Test Missing Information
# -----------------------------
def test_missing_expense_information(expense_app):
    app = expense_app
    # Only enter name
    app.name_entry.insert(0, "Transport")
    with patch(
        "GUI.expense_screen.messagebox.showwarning"
    ) as warning_message:
        app.add_expense()
        warning_message.assert_called_once()

    # Expense should not be added
    assert len(app.expenses) == 0
# -----------------------------
# Test Delete Expense
# -----------------------------
def test_delete_expense(expense_app):
    app = expense_app
    # Add expense manually
    app.expenses.append(
        [
            "Food",
            "20",
            "Groceries"
        ]
    )

    #Add to table
    item = app.tree.insert(
        "",
        tk.END,
        values=(
            "Food",
            "20",
            "Groceries"
        )
    )

    #Select expense
    app.tree.selection_set(item)
    with patch(
        "GUI.expense_screen.messagebox.askyesno",
        return_value=True
    ):
        app.delete_expense()

    #Check if table is empty
    assert len(app.tree.get_children()) == 0

# -----------------------------
# Test Delete Without Selection
# -----------------------------
def test_delete_without_selection(expense_app):
    app = expense_app
    with patch(
        "GUI.expense_screen.messagebox.showwarning"
    ) as warning_message:
        app.delete_expense()
        warning_message.assert_called_once()

# -----------------------------
# Test Edit Expense
# -----------------------------
def test_edit_expense(expense_app):
    app = expense_app
    # Add expense to table
    item = app.tree.insert(
        "",
        tk.END,
        values=(
            "Cinema",
            "15",
            "Entertainment"
        )
    )
    # Select item
    app.tree.selection_set(item)
    app.edit_expense()
    # Check data moved into fields
    assert app.name_entry.get() == "Cinema"
    assert app.amount_entry.get() == "15"
    assert app.category_entry.get() == "Entertainment"

# -----------------------------
# Test Add Multiple Expenses
# -----------------------------
def test_multiple_expenses(expense_app):
    app = expense_app
    expenses = [
        ("Food", "20", "Groceries"),
        ("Bus", "5", "Transport"),
        ("Movie", "12", "Entertainment")
    ]
    for name, amount, category in expenses:
        app.name_entry.insert(0, name)
        app.amount_entry.insert(0, amount)
        app.category_entry.insert(0, category)
        app.add_expense()
        
    assert len(app.expenses) == 3