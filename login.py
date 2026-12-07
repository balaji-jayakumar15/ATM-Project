import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from db import fetch_one
from dashboard import open_dashboard
from utils import center_window


def login(account_entry, pin_entry, root):

    account_number = account_entry.get().strip()
    pin = pin_entry.get().strip()

    if account_number == "" or pin == "":
        messagebox.showerror(
            "Login Failed",
            "Please enter Account Number and PIN."
        )
        return

    user = fetch_one(
        """
        SELECT *
        FROM users
        WHERE account_number=%s
        AND pin=%s
        """,
        (
            account_number,
            pin
        )
    )

    if user:

        messagebox.showinfo(
            "Success",
            f"Welcome {user['customer_name']}"
        )

        root.destroy()

        open_dashboard(user)

    else:

        messagebox.showerror(
            "Login Failed",
            "Invalid Account Number or PIN."
        )


def open_login():

    root = tk.Tk()

    root.title("SMART ATM Login")

    root.iconbitmap("assets/atm.ico")

    root.configure(bg="#0B3D91")

    root.resizable(False, False)

    center_window(root, 450, 550)

    # ---------------- Logo ----------------

    try:

        logo = Image.open("assets/atm_logo.png")

        logo = logo.resize((100, 100))

        logo_img = ImageTk.PhotoImage(logo)

        tk.Label(
            root,
            image=logo_img,
            bg="#0B3D91"
        ).pack(pady=10)

    except:

        tk.Label(
            root,
            text="🏦",
            font=("Arial", 40),
            bg="#0B3D91",
            fg="white"
        ).pack(pady=10)

    # ---------------- Title ----------------

    tk.Label(

        root,

        text="SMART ATM",

        font=("Arial", 22, "bold"),

        bg="#0B3D91",

        fg="white"

    ).pack()

    tk.Label(

        root,

        text="Secure ATM Transaction System",

        font=("Arial", 11),

        bg="#0B3D91",

        fg="white"

    ).pack(pady=(0, 20))

    # ---------------- Account ----------------

    tk.Label(

        root,

        text="Account Number",

        bg="#0B3D91",

        fg="white",

        font=("Arial", 11)

    ).pack()

    account_entry = tk.Entry(

        root,

        width=28,

        font=("Arial", 12)

    )

    account_entry.pack(pady=8)

    # ---------------- PIN ----------------

    tk.Label(

        root,

        text="PIN",

        bg="#0B3D91",

        fg="white",

        font=("Arial", 11)

    ).pack()

    pin_entry = tk.Entry(

        root,

        width=28,

        font=("Arial", 12),

        show="*"

    )

    pin_entry.pack(pady=8)

    # ---------------- Login Button ----------------

    tk.Button(

        root,

        text="LOGIN",

        width=20,

        height=2,

        bg="#27AE60",

        fg="white",

        font=("Arial", 11, "bold"),

        command=lambda: login(
            account_entry,
            pin_entry,
            root
        )

    ).pack(pady=25)

    # ---------------- Footer ----------------

    tk.Label(

        root,

        text="Developed by Balaji J",

        bg="#0B3D91",

        fg="white",

        font=("Arial", 10)

    ).pack(side="bottom", pady=15)

    root.mainloop()


if __name__ == "__main__":
    open_login()