import tkinter as tk
from tkinter import ttk
from db import fetch_all
from utils import center_window


def open_statement(user):

    window = tk.Toplevel()

    window.title("Mini Statement")
    window.iconbitmap("assets/atm.ico")
    center_window(window,800,600)

    tk.Label(
        window,
        text="Mini Statement",
        font=("Arial",16,"bold")
    ).pack(pady=10)

    columns = (
        "ID",
        "Type",
        "Amount",
        "Balance",
        "Date"
    )

    tree = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=12
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor="center")

    tree.pack(fill="both", expand=True, padx=10, pady=10)

    transactions = fetch_all(
        """
        SELECT
        transaction_id,
        transaction_type,
        amount,
        balance_after_transaction,
        transaction_time

        FROM transactions

        WHERE account_number=%s

        ORDER BY transaction_time DESC

        LIMIT 10
        """,
        (user["account_number"],)
    )

    for transaction in transactions:

        tree.insert(
            "",
            "end",
            values=(
                transaction["transaction_id"],
                transaction["transaction_type"],
                f"₹ {transaction['amount']:.2f}",
                f"₹ {transaction['balance_after_transaction']:.2f}",
                transaction["transaction_time"]
            )
        )