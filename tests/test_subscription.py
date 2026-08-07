#Testing Subscription Module
import pytest
import tkinter as tk
from unittest.mock import patch

from GUI.subscription_screen import SubscriptionScreen
# -----------------------------
# Fixture - Creates test window
# -----------------------------
@pytest.fixture
def subscription_app():
    app = SubscriptionScreen()
    yield app

    # Close tkinter after each test
    app.window.destroy()

# -----------------------------
# Test Adding Subscription
# -----------------------------

def test_add_subscription(subscription_app):
    app = subscription_app
    # Insert test data
    app.name_entry.insert(0, "Netflix Basic")
    app.provider_entry.insert(0, "Netflix")
    app.cost_entry.insert(0, "10.99")
    app.frequency.set("Monthly")
    app.date_entry.insert(0, "10/08/2026")
    app.add_subscription()
    # Check subscription stored
    assert len(app.subscriptions) == 1
    assert app.subscriptions[0]["cost"] == 10.99
    assert app.subscriptions[0]["frequency"] == "Monthly"



# -----------------------------
# Test Invalid Cost
# -----------------------------

def test_invalid_cost(subscription_app):
    app = subscription_app
    app.name_entry.insert(0, "Spotify Premium")
    app.provider_entry.insert(0, "Spotify")
    app.cost_entry.insert(0, "abc")
    app.frequency.set("Monthly")
    app.date_entry.insert(0, "10/08/2026")
    with patch(
        "GUI.subscription_screen.messagebox.showerror"
    ) as error_message:

        app.add_subscription()
        error_message.assert_called_once()

    # Subscription should not be added
    assert len(app.subscriptions) == 0

# -----------------------------
# Test Missing Fields
# -----------------------------

def test_missing_information(subscription_app):
    app = subscription_app
    app.name_entry.insert(0, "Disney+ Standard")
    # Other fields empty
    with patch(
        "GUI.subscription_screen.messagebox.showwarning"
    ) as warning_message:
        app.add_subscription()
        warning_message.assert_called_once()

    assert len(app.subscriptions) == 0



# -----------------------------
# Test Monthly Calculation
# -----------------------------

def test_monthly_cost_calculation(subscription_app):
    app = subscription_app
    app.subscriptions = [
        {
            "cost": 10,
            "frequency": "Monthly"
        },
        {
            "cost": 20,
            "frequency": "Monthly"
        }
    ]
    app.update_total()
    assert app.total_label["text"] == (
        "Total Monthly Cost: €30.00"
    )

# -----------------------------
# Test Weekly Conversion
# -----------------------------

def test_weekly_subscription_calculation(subscription_app):
    app = subscription_app
    app.subscriptions = [
        {
            "cost": 10,
            "frequency": "Weekly"
        }
    ]

    app.update_total()
    assert app.total_label["text"] == (
        "Total Monthly Cost: €40.00"
    )

# -----------------------------
# Test Yearly Conversion
# -----------------------------
def test_yearly_subscription_calculation(subscription_app):
    app = subscription_app
    app.subscriptions = [
        {
            "cost": 120,
            "frequency": "Yearly"
        }
    ]
    app.update_total()
    assert app.total_label["text"] == (
        "Total Monthly Cost: €10.00"
    )

# -----------------------------
# Test Delete Subscription
# -----------------------------

def test_delete_subscription(subscription_app):
    app = subscription_app
    app.subscriptions.append(
        {
            "cost": 15,
            "frequency": "Monthly"
        }
    )

    item = app.tree.insert(
        "",
        tk.END,
        values=(
            "Netflix",
            "Netflix",
            "€15.00",
            "Monthly",
            "10/08/2026"
        )
    )

    app.tree.selection_set(item)
    with patch(
        "GUI.subscription_screen.messagebox.askyesno",
        return_value=True
    ):

        app.delete_subscription()
    assert len(app.subscriptions) == 0