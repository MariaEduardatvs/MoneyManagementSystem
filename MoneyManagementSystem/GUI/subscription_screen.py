# MoneyManagementSystem 
# Subscription Monitoring Prototype
# subscription_screen.py
# Kripa Shrestha 
# 24141356


# -- Import for the Tkinter library to create the GUI, 
# themed Tkinter widgets,
# messagebox for displaying pop-up messages (currently unused)-- #
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

#Creates the Subscription Monitoring window
class SubscriptionScreen: 

    def __init__(self):

        #Main app window
        self.window = tk.Tk()
        self.window.title("Money Management System")

        self.window.geometry("900x700")
        self.window.configure(bg="#F4F6F8")

        #Store subscriptions in a list
        self.subscriptions = []

        self.create_widgets() #gui widgets

    def create_widgets(self):

        # -- Title -- #
        title = tk.Label(
            self.window,
            text="Subscription Monitoring",
            font=("Arial", 20, "bold"),
            bg="#F4F6F8"
        )
        title.pack(pady=15) #Position the title using pack layout
        
# -- Form --#
        form = tk.Frame(self.window, bg="#F4F6F8")
        form.pack()

        tk.Label(
            form,
            text="Subscription Name:",
            bg="#F4F6F8"
        ).grid(row=0, column=0, padx=10, pady=8)

        self.name_entry = tk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1)

        tk.Label(
            form,
            text="Provider:",
            bg="#F4F6F8"
        ).grid(row=1, column=0, padx=10, pady=8)

        self.provider_entry = tk.Entry(form, width=30)
        self.provider_entry.grid(row=1, column=1)

        tk.Label(
            form,
            text="Cost (€):",
            bg="#F4F6F8"
        ).grid(row=2, column=0, padx=10, pady=8)

        self.cost_entry = tk.Entry(form, width=30)
        self.cost_entry.grid(row=2, column=1)

        tk.Label(
            form,
            text="Billing Frequency:",
            bg="#F4F6F8"
        ).grid(row=3, column=0, padx=10, pady=8)

        self.frequency = ttk.Combobox(
            form,
            values=["Weekly", "Monthly", "Yearly"],
            state="readonly",
            width=27
        )

        self.frequency.current(1) #Set "Monthly" as the default option
        self.frequency.grid(row=3, column=1)  #Display the combobox

        tk.Label(
            form,
            text="Payment Date:",
            bg="#F4F6F8"
        ).grid(row=4, column=0, padx=10, pady=8)

        self.date_entry = tk.Entry(form, width=30)
        self.date_entry.grid(row=4, column=1)

        # -- Buttons -- #

        #Button to add a new subscription
        self.add_button = tk.Button(
            self.window,
            text="Add Subscription",
            width=20,
            bg="#4CAF50",
            fg="white",
            command=self.add_subscription
        )

        self.add_button.pack(pady=15)

        # -- Table -- #

        columns = (
            "Subscription",
            "Provider",
            "Cost (€)",
            "Frequency",
            "Payment Date"
        )

        #Treeview widget to display the subscriptions
        self.tree = ttk.Treeview(
            self.window,
            columns=columns,
            show="headings",
            height=8
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")

        self.tree.pack(pady=10)

        # -- Total -- #
        #Label to display the total monthly subscription cost, initially set to €0.00
        self.total_label = tk.Label(
            self.window,
            text="Total Monthly Cost: €0.00",
            font=("Arial", 12, "bold"),
            bg="#F4F6F8"
        )

        self.total_label.pack(pady=10)

        # -- Buttons -- #

        #Frame to hold the buttons
        button_frame = tk.Frame(self.window, bg="#F4F6F8")
        button_frame.pack()

        #Button for editing the selected subscription 
        tk.Button(
            button_frame,
            text="Edit Selected",
            width=18,
            bg="#2196F3",
            fg="white",
            command=self.edit_subscription
        ).grid(row=0, column=0, padx=10)

        #Button for deleting the selected subscription
        tk.Button(
            button_frame,
            text="Delete Selected",
            width=18,
            bg="#F44336",
            fg="white",
            command=self.delete_subscription
        ).grid(row=0, column=1, padx=10)

 # -- Add -- #

    def add_subscription(self):

        #Get user input from the form and remove extra spaces
        name = self.name_entry.get().strip()
        provider = self.provider_entry.get().strip()
        cost = self.cost_entry.get().strip()
        frequency = self.frequency.get()
        renewal = self.date_entry.get().strip()

        #Checking that all fields have been completed
        if "" in [name, provider, cost, renewal]:

            # Display a warning if any field is empty
            messagebox.showwarning(
                "Missing Information",
                "Please complete all fields."
            )
            return

        # Check that the cost entered is a valid number
        try:
            cost = float(cost)
        except ValueError:
            #Error displayed if the cost is invalid
            messagebox.showerror(
                "Invalid Cost",
                "Please enter a valid number."
            )
            return
        #Store the subscription cost for total calculations
        self.subscriptions.append({
            "cost": cost,
            "frequency": frequency
        })

        #Add the subscription details to the table
        self.tree.insert(
            "",
            tk.END,
            values=(
                name,
                provider,
                f"€{cost:.2f}",
                frequency,
                renewal
            )
        )

        self.update_total() #Update the total monthly cost
        self.clear_entries() #Clear the input fields to make it ready for the next entry

    # -- Edit -- #

    def edit_subscription(self):

        selected = self.tree.selection()

        #Check that a subscription has been selected
        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a subscription."
            )
            return
        
        #Get the values from the selected row
        values = self.tree.item(selected)["values"]

        #Display the selected values in the input fields
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, values[0])

        self.provider_entry.delete(0, tk.END)
        self.provider_entry.insert(0, values[1])

        self.cost_entry.delete(0, tk.END)
        self.cost_entry.insert(0, str(values[2]).replace("€", "")) #Removes the € symbol before displaying the cost

        self.frequency.set(values[3]) #Set the billing frequency

        #Display the payment date
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, values[4])

        # Get the old cost and frequency
        old_cost = float(str(values[2]).replace("€", ""))
        old_frequency = values[3]

        #Remove the old subscription from the list
        for subscription in self.subscriptions:
            if (
                subscription["cost"] == old_cost and
                subscription["frequency"] == old_frequency
            ):
                self.subscriptions.remove(subscription)
                break

        # Remove the selected row from the table
        self.tree.delete(selected)

        # Update the monthly total after removing the old subscription
        self.update_total()

    # -- Delete -- #

    def delete_subscription(self):

        selected = self.tree.selection()

        #Check for if a subscription has been selected
        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a subscription."
            )
            return
        
        # Ask the user to confirm the deletion
        answer = messagebox.askyesno(
            "Delete Subscription",
            "Are you sure you want to delete this subscription?"
        )

        if answer:

            values = self.tree.item(selected)["values"] #Get the values from the selected row

            cost = float(str(values[2]).replace("€", "")) #Convert the stored cost back to a float

            frequency = values[3]

            #removing the old subscription from the list too
            for subscription in self.subscriptions:
                if subscription["cost"] == cost and subscription["frequency"] == frequency:
                    self.subscriptions.remove(subscription)
                    break

            self.tree.delete(selected) #Remove row from table
            self.update_total() #Recalculate the total monthly cost

    # -- Total -- #

    def update_total(self):

        # Add together all stored subscription costs
        total =  0

        for subscription in self.subscriptions:
            cost = subscription["cost"]
            frequency = subscription["frequency"]

            if frequency == "Weekly":
                total += cost * 4

            elif frequency == "Monthly":
                total += cost

            elif frequency == "Yearly":
                total += cost / 12

        # Update the total cost label
        self.total_label.config(
            text=f"Total Monthly Cost: €{total:.2f}"
        )

    # -- Clear -- #
    def clear_entries(self):
        #Clear each text entry field
        self.name_entry.delete(0, tk.END)
        self.provider_entry.delete(0, tk.END)
        self.cost_entry.delete(0, tk.END)
        self.frequency.current(1) #Reset the billing frequency to monthly
        self.date_entry.delete(0, tk.END) #Clear the payment date field

    def run(self):
        self.window.mainloop() #Keeps the application running until the user closes the window