#subscription_screen.py
#Kripa Shrestha 24141356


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
        #(Currently unused until add/edit/delete functionality is implemented)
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
            text="Monthly Cost (€):",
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
        # Command is commented out because the function has not been implemented yet.
        self.add_button = tk.Button(
            self.window,
            text="Add Subscription",
            width=20,
            bg="#4CAF50",
            fg="white",
            #command=self.add_subscription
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

        #Button for editing the selected subscription - functionality will be added later
        tk.Button(
            button_frame,
            text="Edit Selected",
            width=18,
            bg="#2196F3",
            fg="white",
            #command=self.edit_subscription
        ).grid(row=0, column=0, padx=10)

        #Button for deleting the selected subscription - functionality will be added later
        tk.Button(
            button_frame,
            text="Delete Selected",
            width=18,
            bg="#F44336",
            fg="white",
            #command=self.delete_subscription
        ).grid(row=0, column=1, padx=10)

    

    def run(self):
        self.window.mainloop() #Keeps the application running until the user closes the window