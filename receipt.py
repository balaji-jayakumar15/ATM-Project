import tkinter as tk
from utils import center_window


def show_receipt(transaction):

    window = tk.Toplevel()

    window.title("ATM Receipt")
    window.iconbitmap("assets/atm.ico")
    center_window(window,600,450)
    window.resizable(False, False)
    window.configure(bg="white")

    tk.Label(
        window,
        text="SMART ATM RECEIPT",
        font=("Arial",18,"bold"),
        bg="white",
        fg="blue"
    ).pack(pady=15)

    tk.Frame(window,height=2,bg="black").pack(fill="x",padx=20,pady=5)

    labels = [

        ("Transaction ID", transaction["id"]),

        ("Customer Name", transaction["customer"]),

        ("Account Number", transaction["account"]),

        ("Transaction", transaction["type"]),

        ("Amount", f"₹ {transaction['amount']:.2f}"),

        ("Balance", f"₹ {transaction['balance']:.2f}"),

        ("Date", transaction["date"]),

        ("Status", transaction.get("status", "SUCCESS"))

    ]

    for title, value in labels:

        frame = tk.Frame(window,bg="white")
        frame.pack(fill="x",padx=20,pady=4)

        tk.Label(
            frame,
            text=title + " :",
            width=18,
            anchor="w",
            font=("Arial",11,"bold"),
            bg="white"
        ).pack(side="left")

        tk.Label(
            frame,
            text=value,
            font=("Arial",11),
            bg="white"
        ).pack(side="left")

    tk.Frame(window,height=2,bg="black").pack(fill="x",padx=20,pady=10)

    tk.Button(
        window,
        text="Close",
        width=15,
        bg="red",
        fg="white",
        command=window.destroy
    ).pack(pady=15)