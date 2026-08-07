import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class BudgetScreen:
    #create box
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Money Management System")
        self.window.geometry("850x650")
        self.window.configure(bg="#F4F6F8") 
        self.budgets = []
        self.create_widgets()
    
    def create_widgets(self):
        title = tk.Label(self.window, text="Budget Management", font=("Arial", 20, "bold"), bg="#F4F6F8")
        title.pack(pady=15) 
        form = tk.Frame(self.window, bg="#F4F6F8")
        form.pack()	
    
       #month,income, savings, total expenses
        tk.Label(form,text="Month:", bg="#F4F6F8").grid(row=0, column=0, padx=10, pady=8, sticky="e")    
        self.month_entry = tk.Entry(form, width=30)	
        self.month_entry.grid(row=0, column=1)
        
        tk.Label(form, text="Income:", bg="#F4F6F8").grid(row=1, column=0, padx=10, pady=8, sticky="e")
        self.income_entry = tk.Entry(form, width=30)
        self.income_entry.grid(row=1, column=1)
        
        tk.Label(form, text="Desired Savings:", bg="#F4F6F8").grid(row=2, column=0, padx=10, pady=8, sticky="e")
        self.savings_entry = tk.Entry(form, width=30)
        self.savings_entry.grid(row=2, column=1)

        tk.Label(form,text="Total Expenses:",bg="#F4F6F8").grid(row=3, column=0, padx=10, pady=8, sticky="e")
        self.expenses_entry = tk.Entry(form, width=30)
        self.expenses_entry.grid(row=3, column=1)
        #confirm
        self.add_button = tk.Button(self.window,text="Confirm Budget",width=20,bg="#4CAF50",fg="white",
                                    command=self.add_budget)
        self.add_button.pack(pady=15)
        columns = ("Month", "Income", "Desired Savings", "Total Expenses")
 
    
        self.tree = ttk.Treeview(self.window,columns=columns,show="headings",height=8)
        #headings of parts
        self.tree.heading("Month", text="Month") 
        self.tree.heading("Income", text="Income")
        self.tree.heading("Desired Savings", text="Desired Savings")
        self.tree.heading("Total Expenses", text="Total Expenses")	

        self.tree.column("Month", width=150, anchor="center")
        self.tree.column("Income", width=150, anchor="center") 
        self.tree.column("Desired Savings", width=150, anchor="center")
        self.tree.column("Total Expenses", width=150, anchor="center") 
        self.tree.pack(pady=10) 


        button_frame = tk.Frame(self.window, bg="#F4F6F8") 
        button_frame.pack(pady=10)

        self.edit_button = tk.Button(button_frame,text="Edit Selected",width=18, bg="#2196F3",fg="white",
                                     command=self.edit_budget)
        self.edit_button.grid(row=0, column=0, padx=10) 


        self.delete_button = tk.Button(button_frame,text="Delete selected",width=18,bg="#F44336",fg="white",
                                       command=self.delete_budget)
        self.delete_button.grid(row=0, column=1, padx=10)

 
    def validation_nr(self, value):
        try:
            num = float(value)
            return num>= 0
        except ValueError:
            
            return False
        
    def add_budget(self):
        month = self.month_entry.get().strip()
        income = self.income_entry.get().strip() 
        savings = self.savings_entry.get().strip()
        expenses = self.expenses_entry.get().strip()



        if month == "" or income == "" or savings == "" or expenses == "":
            messagebox.showwarning("error","Missing information, please fill in all fields.") 
            return
        for field, name in [(income, "Income"), (savings, "Savings"), (expenses, "Expenses")]:
            if not self.validation_nr(field):
                messagebox.showwarning("Input Error", f"{name} must be a valid positive number.")
                return

        self.budgets.append([month, income, savings, expenses])
        self.tree.insert("", tk.END,values=(month, income, savings, expenses))

        messagebox.showinfo("Sucess", f"Budget for {month} has been saved")

        self.month_entry.delete(0, tk.END) 
        self.income_entry.delete(0, tk.END)
        self.savings_entry.delete(0, tk.END) 
        self.expenses_entry.delete(0, tk.END)

    def edit_budget(self):
        selected = self.tree.selection()

         

        item = self.tree.item(selected)
        values = item["values"]
  
        self.month_entry.delete(0, tk.END)
        self.month_entry.insert(0, values[0])
    
        self.income_entry.delete(0, tk.END)
        self.income_entry.insert(0, values[1])
 
        self.savings_entry.delete(0, tk.END)
        self.savings_entry.insert(0, values[2])
        
        self.expenses_entry.delete(0, tk.END)	
        self.expenses_entry.insert(0, values[3])

        self.tree.delete(selected)
 


    def delete_budget(self):	
        selected = self.tree.selection()

        answer = messagebox.askyesno(
            "Delete Budget",
            "Are you sure you want to delete this budget?")	

        if answer:
            self.tree.delete(selected)

    def run(self):  
        self.window.mainloop()


if __name__ == "__main__":
    app = BudgetScreen()
    app.run()
    
    