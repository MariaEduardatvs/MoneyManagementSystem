#Testing for Budget Screen
import pytest
import tkinter as tk
from unittest.mock import patch

from GUI.budget_window import BudgetScreen

# -----------------------------
# Fixture - Create Budget App
# -----------------------------

@pytest.fixture
def budget_app():
    app = BudgetScreen()
    yield app
    app.window.destroy()

# -----------------------------
# Test Add Valid Budget
# -----------------------------
def test_add_budget(budget_app):
    app = budget_app

    # Enter budget details
    app.month_entry.insert(0, "January")
    app.income_entry.insert(0, "3000")
    app.savings_entry.insert(0, "500")
    app.expenses_entry.insert(0, "1500")
    with patch(
        "GUI.budget_window.messagebox.showinfo"
    ):
        app.add_budget()

    # Check budget stored
    assert len(app.budgets) == 1

    assert app.budgets[0] == [
        "January",
        "3000",
        "500",
        "1500"
    ]

# -----------------------------
# Test Missing Information
# -----------------------------
def test_missing_information(budget_app):
    app = budget_app
    # Only enter month
    app.month_entry.insert(0, "January")
    with patch(
        "GUI.budget_window.messagebox.showwarning"
    ) as warning_message:
        app.add_budget()
        warning_message.assert_called_once()

    # Budget should not be saved
    assert len(app.budgets) == 0

# -----------------------------
# Test Invalid Number Input
# -----------------------------
def test_invalid_number(budget_app):
    app = budget_app
    app.month_entry.insert(0, "January")
    app.income_entry.insert(0, "abc")
    app.savings_entry.insert(0, "500")
    app.expenses_entry.insert(0, "1000")

    with patch(
        "GUI.budget_window.messagebox.showwarning"
    ) as warning_message:
        app.add_budget()
        warning_message.assert_called_once()

    assert len(app.budgets) == 0
# -----------------------------
# Test Positive Number Validation
# -----------------------------
def test_validation_number(budget_app):
    app = budget_app
    assert app.validation_nr("100") == True
    assert app.validation_nr("0") == True
    assert app.validation_nr("-50") == False
    assert app.validation_nr("abc") == False
# -----------------------------
# Test Edit Budget
# -----------------------------
def test_edit_budget(budget_app):
    app = budget_app
    item = app.tree.insert(
        "",
        tk.END,
        values=(
            "February",
            "4000",
            "700",
            "2000"
        )
    )

    app.tree.selection_set(item)
    app.edit_budget()
    assert app.month_entry.get() == "February"
    assert app.income_entry.get() == "4000"
    assert app.savings_entry.get() == "700"
    assert app.expenses_entry.get() == "2000"

# -----------------------------
# Test Delete Budget
# -----------------------------
def test_delete_budget(budget_app):
    app = budget_app
    item = app.tree.insert(
        "",
        tk.END,
        values=(
            "March",
            "3500",
            "500",
            "1500"
        )
    )
    app.tree.selection_set(item)

    with patch(
        "GUI.budget_window.messagebox.askyesno",
        return_value=True
    ):
        app.delete_budget()

    assert len(app.tree.get_children()) == 0