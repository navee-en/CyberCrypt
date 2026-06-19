import tkinter as tk
from tkinter import messagebox
import os
from master_auth import verify_password

# ---------------- LOGIN FUNCTION ---------------- #

def authenticate():

    password = password_entry.get()

    if verify_password(password):

        root.destroy()

        os.system("python gui.py")

    else:

        messagebox.showerror(
            "Access Denied",
            "Invalid Password"
        )

# ---------------- WINDOW ---------------- #

root = tk.Tk()

root.title("CyberCrypt Login")
root.geometry("500x400")
root.configure(bg="#0b0f14")
root.resizable(False, False)

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="CYBERCRYPT LOGIN",
    font=("Consolas", 22, "bold"),
    fg="#22d3ee",
    bg="#0b0f14"
)

title.pack(pady=30)

# ---------------- PASSWORD ---------------- #

password_label = tk.Label(
    root,
    text="Password",
    font=("Consolas", 12),
    fg="white",
    bg="#0b0f14"
)

password_label.pack()

password_entry = tk.Entry(
    root,
    show="*",
    width=30,
    font=("Consolas", 12),
    bg="#111827",
    fg="white",
    insertbackground="white"
)

password_entry.pack(pady=10)

# ---------------- LOGIN BUTTON ---------------- #

login_btn = tk.Button(
    root,
    text="LOGIN",
    command=authenticate,
    bg="#8b5cf6",
    fg="white",
    width=20,
    font=("Consolas", 12, "bold")
)

login_btn.pack(pady=20)

# ---------------- FOOTER ---------------- #

footer = tk.Label(
    root,
    text="CyberCrypt Secure Encryption System",
    fg="#22c55e",
    bg="#0b0f14",
    font=("Consolas", 10)
)

footer.pack(side="bottom", pady=15)

root.mainloop()