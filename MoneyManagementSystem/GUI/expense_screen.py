import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


class ExpenseScreen:

    def __init__(self):

        self.window = tk.Tk()
        self.window.title("Money Management System")

        # Janela maior
        self.window.geometry("850x650")

        self.window.configure(bg="#F4F6F8")

        # List to store expenses
        self.expenses = []

        self.create_widgets()

    def create_widgets(self):

        # Title
        title = tk.Label(
            self.window,
            text="Expense Tracking",
            font=("Arial", 20, "bold"),
            bg="#F4F6F8"
        )
        title.pack(pady=15)

        # Form
        form = tk.Frame(self.window, bg="#F4F6F8")
        form.pack()

        # Expense Name
        tk.Label(
            form,
            text="Expense Name:",
            bg="#F4F6F8"
        ).grid(row=0, column=0, padx=10, pady=8)

        self.name_entry = tk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1)

        # Amount
        tk.Label(
            form,
            text="Amount:",
            bg="#F4F6F8"
        ).grid(row=1, column=0, padx=10, pady=8)

        self.amount_entry = tk.Entry(form, width=30)
        self.amount_entry.grid(row=1, column=1)

        # Category
        tk.Label(
            form,
            text="Category:",
            bg="#F4F6F8"
        ).grid(row=2, column=0, padx=10, pady=8)

        self.category_entry = tk.Entry(form, width=30)
        self.category_entry.grid(row=2, column=1)

        # Add Button
        self.add_button = tk.Button(
            self.window,
            text="Add Expense",
            width=20,
            bg="#4CAF50",
            fg="white",
            command=self.add_expense
        )

        self.add_button.pack(pady=15)

        # Expense Table
        columns = ("Name", "Amount", "Category")

        self.tree = ttk.Treeview(
            self.window,
            columns=columns,
            show="headings",
            height=8
        )

        self.tree.heading("Name", text="Expense Name")
        self.tree.heading("Amount", text="Amount")
        self.tree.heading("Category", text="Category")

        self.tree.column("Name", width=250)
        self.tree.column("Amount", width=120, anchor="center")
        self.tree.column("Category", width=200, anchor="center")

        self.tree.pack(pady=10)

        # Buttons Frame
        button_frame = tk.Frame(self.window, bg="#F4F6F8")
        button_frame.pack(pady=10)

        # Edit Button
        self.edit_button = tk.Button(
            button_frame,
            text="Edit Selected",
            width=18,
            bg="#2196F3",
            fg="white",
            command=self.edit_expense
        )

        self.edit_button.grid(row=0, column=0, padx=10)

        # Delete Button
        self.delete_button = tk.Button(
            button_frame,
            text="Delete Selected",
            width=18,
            bg="#F44336",
            fg="white",
            command=self.delete_expense
        )

        self.delete_button.grid(row=0, column=1, padx=10)

   
    # Add Expense
   
    def add_expense(self):

        name = self.name_entry.get().strip()
        amount = self.amount_entry.get().strip()
        category = self.category_entry.get().strip()

        if name == "" or amount == "" or category == "":
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        self.expenses.append([name, amount, category])

        self.tree.insert(
            "",
            tk.END,
            values=(name, amount, category)
        )

        self.name_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)

   
    # Edit Expense
   
    def edit_expense(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select an expense to edit."
            )
            return

        item = self.tree.item(selected)
        values = item["values"]

        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, values[0])

        self.amount_entry.delete(0, tk.END)
        self.amount_entry.insert(0, values[1])

        self.category_entry.delete(0, tk.END)
        self.category_entry.insert(0, values[2])

        self.tree.delete(selected)

  
    # Delete Expense
    
    def delete_expense(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select an expense to delete."
            )
            return

        answer = messagebox.askyesno(
            "Delete Expense",
            "Are you sure you want to delete this expense?"
        )

        if answer:
            self.tree.delete(selected)

    def run(self):
        self.window.mainloop()