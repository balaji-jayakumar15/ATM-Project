import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from utils import center_window
from db import fetch_one, execute_query
from receipt import show_receipt


def deposit_money(user, amount_entry, balance_label):

    try:

        amount = float(amount_entry.get())

        if amount <= 0:
            messagebox.showerror(
                "Invalid Amount",
                "Please enter a valid amount."
            )
            return

        account = fetch_one(
            "SELECT balance FROM users WHERE account_number=%s",
            (user["account_number"],)
        )

        current_balance = float(account["balance"])

        new_balance = current_balance + amount

        execute_query(
            """
            UPDATE users
            SET balance=%s
            WHERE account_number=%s
            """,
            (
                new_balance,
                user["account_number"]
            )
        )

        execute_query(
            """
            INSERT INTO transactions
            (
                account_number,
                transaction_type,
                amount,
                balance_after_transaction
            )

            VALUES
            (%s,%s,%s,%s)
            """,
            (
                user["account_number"],
                "Deposit",
                amount,
                new_balance
            )
        )

        latest = fetch_one(
            """
            SELECT transaction_id
            FROM transactions
            ORDER BY transaction_id DESC
            LIMIT 1
            """
        )

        balance_label.config(
            text=f"Current Balance : ₹ {new_balance:.2f}"
        )

        amount_entry.delete(0, tk.END)

        show_receipt({

            "id": latest["transaction_id"],

            "customer": user["customer_name"],

            "account": user["account_number"],

            "type": "Deposit",

            "amount": amount,

            "balance": new_balance,

            "date": datetime.now().strftime(
                "%d-%m-%Y %I:%M:%S %p"
            )

        })

    except ValueError:

        messagebox.showerror(
            "Error",
            "Please enter numbers only."
        )


def open_deposit(user):

    window = tk.Toplevel()

    window.title("Deposit Money")
    window.iconbitmap("assets/atm.ico")

    center_window(window,600,450)

    window.resizable(False, False)

    window.configure(bg="#ECF0F1")

    tk.Label(
        window,
        text="Deposit Money",
        font=("Arial",18,"bold"),
        bg="#ECF0F1",
        fg="#2C3E50"
    ).pack(pady=15)

    tk.Label(
        window,
        text=f"Account Number : {user['account_number']}",
        font=("Arial",11),
        bg="#ECF0F1"
    ).pack()

    balance = fetch_one(
        """
        SELECT balance
        FROM users
        WHERE account_number=%s
        """,
        (user["account_number"],)
    )

    balance_label = tk.Label(
        window,
        text=f"Current Balance : ₹ {balance['balance']:.2f}",
        font=("Arial",12,"bold"),
        fg="green",
        bg="#ECF0F1"
    )

    balance_label.pack(pady=15)

    tk.Label(
        window,
        text="Enter Deposit Amount",
        font=("Arial",11),
        bg="#ECF0F1"
    ).pack()

    amount_entry = tk.Entry(
        window,
        width=25,
        font=("Arial",12)
    )

    amount_entry.pack(pady=10)

    tk.Button(
        window,
        text="Deposit",
        width=18,
        height=2,
        bg="#27AE60",
        fg="white",
        font=("Arial",11,"bold"),
        command=lambda: deposit_money(
            user,
            amount_entry,
            balance_label
        )
    ).pack(pady=20)