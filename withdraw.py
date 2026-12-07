import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from utils import center_window
from db import fetch_one, execute_query
from duplicate_checker import is_duplicate_transaction
from receipt import show_receipt


def withdraw_money(user, amount_entry, balance_label):

    try:

        amount = float(amount_entry.get())

        if amount <= 0:
            messagebox.showerror(
                "Invalid Amount",
                "Please enter a valid amount."
            )
            return

        account = fetch_one(
            """
            SELECT balance
            FROM users
            WHERE account_number=%s
            """,
            (user["account_number"],)
        )

        current_balance = float(account["balance"])

        # ---------- Balance Check ----------

        if amount > current_balance:

            messagebox.showerror(
                "Insufficient Balance",
                "You don't have enough balance."
            )

            return

        # ---------- Duplicate Transaction Detection ----------

        if is_duplicate_transaction(
            user["account_number"],
            amount
        ):

            answer = messagebox.askyesno(
                "Duplicate Transaction",
                f"""
Possible Duplicate Transaction Detected

A withdrawal of ₹{amount:.2f}

was already made within the

last 30 seconds.

Do you want to continue?
"""
            )

            if not answer:
                return

        # ---------- Update Balance ----------

        new_balance = current_balance - amount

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

        # ---------- Insert Transaction ----------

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
                "Withdraw",
                amount,
                new_balance
            )
        )

        # ---------- Get Latest Transaction ----------

        latest = fetch_one(
            """
            SELECT transaction_id
            FROM transactions
            ORDER BY transaction_id DESC
            LIMIT 1
            """
        )

        # ---------- Update Balance Label ----------

        balance_label.config(
            text=f"Current Balance : ₹ {new_balance:.2f}"
        )

        amount_entry.delete(0, tk.END)

        # ---------- Risk Indicator ----------

        if amount >= 50000:
            status = "🔴 HIGH VALUE TRANSACTION"

        elif amount >= 20000:
            status = "🟠 LARGE TRANSACTION"

        else:
            status = "🟢 NORMAL TRANSACTION"

        # ---------- Show Receipt ----------

        show_receipt({

            "id": latest["transaction_id"],

            "customer": user["customer_name"],

            "account": user["account_number"],

            "type": "Withdraw",

            "amount": amount,

            "balance": new_balance,

            "date": datetime.now().strftime(
                "%d-%m-%Y %I:%M:%S %p"
            ),

            "status": status

        })

    except ValueError:

        messagebox.showerror(
            "Error",
            "Please enter numbers only."
        )


def open_withdraw(user):

    window = tk.Toplevel()

    window.title("Withdraw Money")
    window.iconbitmap("assets/atm.ico")

    center_window(window,600,450)

    window.resizable(False, False)

    window.configure(bg="#ECF0F1")

    tk.Label(
        window,
        text="Withdraw Money",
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
        text="Enter Withdrawal Amount",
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
        text="Withdraw",
        width=18,
        height=2,
        bg="#E74C3C",
        fg="white",
        font=("Arial",11,"bold"),
        command=lambda: withdraw_money(
            user,
            amount_entry,
            balance_label
        )
    ).pack(pady=20)