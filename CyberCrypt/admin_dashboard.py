import tkinter as tk
from tkinter import messagebox
from stats import get_stats
from report_generator import generate_report
import os

admin = tk.Tk()

admin.title("CyberCrypt Admin Dashboard")
admin.geometry("900x700")
admin.configure(bg="#0b0f14")
admin.resizable(False, False)

#-----------------TITLE-----------------#

title = tk.Label(
    admin,
    text="ADMIN SECURITY DASHBOARD",
    font=("Consolas", 22, "bold"),
    fg="#22d3ee",
    bg="#0b0f14"
)

title.pack(pady=20)

#-----------------STATISTICS--------------#

stats_frame = tk.Frame(
    admin,
    bg="#0b0f14"
)

stats_frame.pack(pady=10)

#-------------------FILE ENCRYPTION------------------#

encrypted_card = tk.Label(
    stats_frame,
    text="Files Encrypted\n0",
    width=20,
    height=5,
    bg="#111827",
    fg="#22d3ee",
    font=("Consolas", 12, "bold"),
    relief="ridge"
)

encrypted_card.grid(
    row=0,
    column=0,
    padx=10
)

#----------------------- DECRYPTION------------------#

decrypted_card = tk.Label(
    stats_frame,
    text="Files Decrypted\n0",
    width=20,
    height=5,
    bg="#111827",
    fg="#22c55e",
    font=("Consolas", 12, "bold"),
    relief="ridge"
)

decrypted_card.grid(
    row=0,
    column=1,
    padx=10
)

#-----------------------ACTIVITY---------------#

activity_card = tk.Label(
    stats_frame,
    text="Last Activity",
    width=30,
    height=5,
    bg="#111827",
    fg="#facc15",
    font=("Consolas", 12, "bold"),
    relief="ridge"
)

activity_card.grid(
    row=0,
    column=2,
    padx=10
)

#-----------------------REFRESH DASHBORAD------------------#

def refresh_stats():

    stats = get_stats()

    encrypted_card.config(
        text=f"Files Encrypted\n{stats['encrypted']}"
    )

    decrypted_card.config(
        text=f"Files Decrypted\n{stats['decrypted']}"
    )

    activity_card.config(
        text=f"Last Activity\n{stats['last_activity']}"
    )

    admin.after(
        2000,
        refresh_stats
    )

#--------------------------- ACTIVITY VIEWER LOG----------------------#

log_frame = tk.LabelFrame(
    admin,
    text="SYSTEM LOGS",
    bg="#111827",
    fg="#22d3ee",
    font=("Consolas", 12, "bold")
)

log_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

log_text = tk.Text(
    log_frame,
    bg="#0f172a",
    fg="#22c55e",
    font=("Consolas", 10)
)

log_text.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

#----------------------LOAD LOGS------------------#

def load_logs():

    log_text.delete(
        "1.0",
        tk.END
    )

    try:

        with open(
            "activity.log",
            "r"
        ) as file:

            log_text.insert(
                tk.END,
                file.read()
            )

    except:

        log_text.insert(
            tk.END,
            "No logs found."
        )

    admin.after(
        3000,
        load_logs
    )

#------------------------EXPORT REPORT--------------------#

def export_report():

    report = f"""
CyberCrypt Security Report

Files Encrypted:
{get_stats()['encrypted']}

Files Decrypted:
{get_stats()['decrypted']}

Last Activity:
{get_stats()['last_activity']}
"""

    with open(
        "security_report.txt",
        "w"
    ) as f:

        f.write(report)

    messagebox.showinfo(
        "Export Complete",
        "security_report.txt created"
    )

#--------------------security-center--------------------#

def open_security_center():

    os.system(
        "python security_center.py"
    )

#------------------------ create-report-------------------------------#

def create_report():

    report = generate_report()

    messagebox.showinfo(
        "Success",
        f"Report Generated:\n{report}"
    )

#--------------------------RESET STATISTICS------------------#

def reset_statistics():

    with open(
        "stats.txt",
        "w"
    ) as f:

        f.write("0,0,None")

    messagebox.showinfo(
        "Reset",
        "Statistics Reset Successfully"
    )

#----------------BUTTONS--------------------#

button_frame = tk.Frame(
    admin,
    bg="#0b0f14"
)

button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="EXPORT REPORT",
    command=export_report,
    bg="#3b82f6",
    fg="white",
    width=20
).grid(row=0,column=0,padx=10)

tk.Button(
    button_frame,
    text="GENERATE REPORT",
    command=create_report,
    bg="#8b5cf6",
    fg="white",
    width=20
).grid(row=1,column=0,padx=10,pady=10)

tk.Button(
    button_frame,
    text="SECURITY CENTER",
    command=open_security_center,
    bg="#facc15",
    fg="black",
    width=20
).grid(
    row=1,
    column=1,
    padx=10,
    pady=10
)

tk.Button(
    button_frame,
    text="RESET STATS",
    command=reset_statistics,
    bg="#ef4444",
    fg="white",
    width=20
).grid(row=0,column=1,padx=10)

tk.Button(
    button_frame,
    text="REFRESH",
    command=load_logs,
    bg="#22c55e",
    fg="white",
    width=20
).grid(row=0,column=2,padx=10)

button_frame = tk.Frame(
    admin,
    bg="#0b0f14"
)

button_frame.pack(pady=10)

#---------------------START DASHBOARD-------------------#
refresh_stats()
load_logs()

admin.mainloop()