import tkinter as tk
from db import fetch_one
from utils import center_window


def open_balance(user):

    window = tk.Toplevel()

    window.title("Balance Enquiry")
    window.iconbitmap("assets/atm.ico")
    center_window(window,600,450)

    account = fetch_one(
        """
        SELECT customer_name,
               account_number,
               balance
        FROM users
        WHERE account_number=%s
        """,
        (user["account_number"],)
    )

    tk.Label(
        window,
        text="Balance Enquiry",
        font=("Arial",16,"bold")
    ).pack(pady=15)

    tk.Label(
        window,
        text=f"Customer : {account['customer_name']}",
        font=("Arial",12)
    ).pack(pady=5)

    tk.Label(
        window,
        text=f"Account No : {account['account_number']}",
        font=("Arial",12)
    ).pack(pady=5)

    tk.Label(
        window,
        text=f"Current Balance : ₹ {account['balance']:.2f}",
        font=("Arial",14,"bold"),
        fg="green"
    ).pack(pady=15)