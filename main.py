import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from utils import center_window
import login


def open_login():
    root.destroy()
    login.open_login()


root = tk.Tk()

root.title("Smart ATM")
center_window(root,650,620)
root.configure(bg="#0B3D91")
logo = Image.open("assets/atm_logo.png")
logo = logo.resize((120,120))

logo_img = ImageTk.PhotoImage(logo)
root.resizable(False, False)
tk.Label(
    root,
    image=logo_img,
    bg="#0B3D91"
).pack(pady=15)

# Title
title = tk.Label(
    root,
    text="🏦 SMART ATM",
    font=("Arial", 26, "bold"),
    bg="#0B3D91",
    fg="white"
)
title.pack(pady=30)

subtitle = tk.Label(
    root,
    text="ATM Transaction Management System",
    font=("Arial", 15),
    bg="#0B3D91",
    fg="white"
)
subtitle.pack()

# Decorative Line
ttk.Separator(root, orient="horizontal").pack(fill="x", padx=50, pady=25)

welcome = tk.Label(
    root,
    text="Welcome",
    font=("Arial", 18, "bold"),
    bg="#0B3D91",
    fg="gold"
)
welcome.pack(pady=10)

enter_btn = tk.Button(
    root,
    text="Enter ATM",
    width=20,
    height=2,
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    command=open_login
)
enter_btn.pack(pady=20)

developer = tk.Label(
    root,
    text="Developed By\nBalaji J",
    font=("Arial", 11),
    bg="#0B3D91",
    fg="white"
)
developer.pack(side="bottom", pady=20)

root.mainloop()