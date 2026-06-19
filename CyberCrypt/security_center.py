import tkinter as tk
from tkinter import messagebox

security = tk.Tk()

security.title("Security Center")
security.geometry("700x500")
security.configure(bg="#0b0f14")

#----------------title------------------#

title = tk.Label(
    security,
    text="SECURITY CENTER",
    font=("Consolas", 22, "bold"),
    fg="#22d3ee",
    bg="#0b0f14"
)

title.pack(pady=20)

#------------------info card---------------#

info_frame = tk.LabelFrame(
    security,
    text="SYSTEM INFORMATION",
    fg="#22d3ee",
    bg="#111827",
    font=("Consolas", 11, "bold")
)

info_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

info = tk.Label(
    info_frame,
    text="""
CyberCrypt Version: 1.0

Encryption: AES-128

Hashing: SHA-256

Developer: Navee

Status: Secure
""",
    fg="#22c55e",
    bg="#111827",
    justify="left",
    font=("Consolas", 10)
)

info.pack(
    anchor="w",
    padx=15,
    pady=10
)

#-----------------------reset activity log------------------------#

def clear_logs():

    open(
        "activity.log",
        "w"
    ).close()

    messagebox.showinfo(
        "Success",
        "Logs Cleared"
    )

#--------------------------buttons----------------------#

tk.Button(
    security,
    text="CLEAR ACTIVITY LOGS",
    command=clear_logs,
    bg="#ef4444",
    fg="white",
    width=30
).pack(pady=10)