import tkinter as tk
from utils import center_window

def open_transfer(user):

    window = tk.Toplevel()

    window.title("Fund Transfer")

    center_window(window,600,450)

    tk.Label(
        window,
        text="Fund Transfer",
        font=("Arial",16,"bold")
    ).pack(pady=20)

    tk.Label(
        window,
        text=f"Account : {user['account_number']}"
    ).pack()