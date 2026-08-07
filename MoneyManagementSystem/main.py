import tkinter as tk
from GUI.expense_screen import ExpenseScreen
from GUI.subscription_screen import SubscriptionScreen
from GUI.budget_window import BudgetScreen


class MainLauncher:

    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Money Management System")
        self.window.geometry("500x450")
        self.window.configure(bg="#F4F6F8")

        #Title
        title = tk.Label(
            self.window,
            text="Money Management System",
            font=("Arial", 22, "bold"),
            bg="#F4F6F8"
        )
        title.pack(pady=40)

        # Expense Tracking
        tk.Button(
            self.window,
            text="Expense Tracking",
            width=25,
            height=2,
            command=self.open_expenses
        ).pack(pady=10)

        # Budget Monitoring
        tk.Button(
            self.window,
            text="Budget Monitoring",
            width=25,
            height=2,
            command=self.open_budget
        ).pack(pady=10)

        # Subscription Monitoring
        tk.Button(
            self.window,
            text="Subscription Monitoring",
            width=25,
            height=2,
            command=self.open_subscriptions
        ).pack(pady=10)

        # Exit
        tk.Button(
            self.window,
            text="Exit",
            width=25,
            height=2,
            command=self.window.destroy
        ).pack(pady=20)

    def open_expenses(self):
        ExpenseScreen().run()

    def open_budget(self):
        BudgetScreen().run()

    def open_subscriptions(self):
        SubscriptionScreen().run()

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    app = MainLauncher()
    app.run()