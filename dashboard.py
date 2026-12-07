import tkinter as tk
from datetime import datetime
from utils import center_window
from deposit import open_deposit
from withdraw import open_withdraw
from balance import open_balance
from statement import open_statement


def update_time(time_label):
    current = datetime.now().strftime("%d-%m-%Y   %I:%M:%S %p")
    time_label.config(text=current)
    time_label.after(1000, lambda: update_time(time_label))


def open_dashboard(user):

    dashboard = tk.Tk()

    dashboard.title("SMART ATM Dashboard")
    dashboard.iconbitmap("assets/atm.ico")

    center_window(dashboard,630,620)

    dashboard.configure(bg="#0B3D91")

    dashboard.resizable(False, False)

    # ---------------- Title ----------------

    tk.Label(
        dashboard,
        text="🏦 SMART ATM",
        font=("Arial", 24, "bold"),
        bg="#0B3D91",
        fg="white"
    ).pack(pady=10)

    tk.Label(
        dashboard,
        text="ATM Transaction Management System",
        font=("Arial", 13),
        bg="#0B3D91",
        fg="white"
    ).pack()

    # ---------------- Time ----------------

    time_label = tk.Label(
        dashboard,
        font=("Arial", 11, "bold"),
        bg="#0B3D91",
        fg="yellow"
    )

    time_label.pack(pady=10)

    update_time(time_label)

    # ---------------- Customer Details ----------------

    details = tk.Frame(
        dashboard,
        bg="white",
        bd=2,
        relief="solid"
    )

    details.pack(
        padx=25,
        pady=10,
        fill="x"
    )

    tk.Label(
        details,
        text=f"Customer Name : {user['customer_name']}",
        font=("Arial", 12, "bold"),
        bg="white"
    ).pack(anchor="w", padx=15, pady=5)

    tk.Label(
        details,
        text=f"Account Number : {user['account_number']}",
        font=("Arial", 12),
        bg="white"
    ).pack(anchor="w", padx=15)

    # ---------------- Buttons ----------------

    button_frame = tk.Frame(
        dashboard,
        bg="#0B3D91"
    )

    button_frame.pack(pady=20)

    btn_width = 22
    btn_height = 2

    tk.Button(
        button_frame,
        text="💰 Deposit",
        width=btn_width,
        height=btn_height,
        bg="#2ECC71",
        fg="white",
        font=("Arial",11,"bold"),
        command=lambda: open_deposit(user)
    ).grid(row=0,column=0,padx=10,pady=10)

    tk.Button(
        button_frame,
        text="💸 Withdraw",
        width=btn_width,
        height=btn_height,
        bg="#E67E22",
        fg="white",
        font=("Arial",11,"bold"),
        command=lambda: open_withdraw(user)
    ).grid(row=0,column=1,padx=10,pady=10)

    tk.Button(
        button_frame,
        text="💳 Balance",
        width=btn_width,
        height=btn_height,
        bg="#3498DB",
        fg="white",
        font=("Arial",11,"bold"),
        command=lambda: open_balance(user)
    ).grid(row=1,column=0,padx=10,pady=10)

    tk.Button(
        button_frame,
        text="📄 Mini Statement",
        width=btn_width,
        height=btn_height,
        bg="#9B59B6",
        fg="white",
        font=("Arial",11,"bold"),
        command=lambda: open_statement(user)
    ).grid(row=1,column=1,padx=10,pady=10)

    tk.Button(
        button_frame,
        text="🚪 Logout",
        width=46,
        height=2,
        bg="#E74C3C",
        fg="white",
        font=("Arial",11,"bold"),
        command=dashboard.destroy
    ).grid(row=2,column=0,columnspan=2,pady=20)

    # ---------------- Footer ----------------

    tk.Label(
        dashboard,
        text="Developed By Balaji J",
        font=("Arial",10),
        bg="#0B3D91",
        fg="white"
    ).pack(side="bottom", pady=10)

    dashboard.mainloop()