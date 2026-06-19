from tkinterdnd2 import TkinterDnD, DND_FILES
import tkinter as tk
from tkinter import messagebox, filedialog
import os
from logger import log_action
import shutil
from tkinter import filedialog

from crypto import (
    encrypt_file,
    decrypt_file,
    encrypt_aes,
    decrypt_aes,
    sha256_hash
)

from stats import (
    get_stats,
    update_encryption,
    update_decryption
)

app = TkinterDnD.Tk()

app.title("CyberCrypt")
app.geometry("900x700")
app.configure(bg="#0b0f14")
app.resizable(False, False)
# ---------------- TITLE ---------------- #
title_text = "CYBERCRYPT SECURITY SYSTEM"

title_label = tk.Label(
    app,
    text="",
    font=("Consolas", 22, "bold"),
    fg="#22d3ee",
    bg="#0b0f14"
)

title_label.pack(pady=15)

i = 0

def animate_title():
    global i

    if i <= len(title_text):
        title_label.config(text=title_text[:i])
        i += 1
    else:
        i = 0

    app.after(150, animate_title)

animate_title()

#---------------- STATUS INDICATOR ---------------- #

status_states = [
    "[●     ] SYSTEM IDLE",
    "[●●    ] ENCRYPTION READY",
    "[●●●   ] SCANNING...",
    "[●●●●  ] PROCESSING...",
    "[●●●●● ] COMPLETE"
]

status_index = 0

status_label = tk.Label(
    app,
    text=status_states[0],
    fg="#22c55e",
    bg="#0b0f14",
    font=("Consolas", 11)
)

status_label.pack()

def animate_status():
    global status_index

    status_label.config(
        text=status_states[status_index]
    )

    status_index = (
        status_index + 1
    ) % len(status_states)

    app.after(800, animate_status)

animate_status()

#----------------DASHBOARD FRAME----------------#

dashboard_frame = tk.Frame(
    app,
    bg="#111827",
    bd=2,
    relief="ridge"
)

dashboard_frame.pack(
    pady=10,
    fill="x",
    padx=20
)

#------------- SECURITY ACTIVITY LOG ----------------#

activity_frame = tk.LabelFrame(
    app,
    text="SECURITY ACTIVITY LOG",
    fg="#22d3ee",
    bg="#111827",
    font=("Consolas", 11, "bold")
)

activity_frame.pack(
    fill="both",
    expand=False,
    padx=20,
    pady=10
)

#------------- ACTIVITY VIEWER ---------------- #

activity_viewer = tk.Text(
    activity_frame,
    height=8,
    bg="#0f172a",
    fg="#22c55e",
    font=("Consolas", 9)
)

activity_viewer.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

#------------------- EXPORT LOG FUNCTION ------------------- #

def export_logs():

    save_path = filedialog.asksaveasfilename(
        defaultextension=".txt"
    )

    if save_path:

        shutil.copy(
            "activity.log",
            save_path
        )

#----------------- CLEAR LOGS FUNCTION ---------------- #

def clear_logs():

    open(
        "activity.log",
        "w"
    ).close()

    load_activity_log()


#--------------- LOAD ACTIVITY LOG FUNCTION ---------------- #

def load_activity_log():

    activity_viewer.delete(
        "1.0",
        tk.END
    )

    try:

        with open(
            "activity.log",
            "r"
        ) as log:

            content = log.read()

            activity_viewer.insert(
                tk.END,
                content
            )

    except FileNotFoundError:

        activity_viewer.insert(
            tk.END,
            "No activity found."
        )

#----------------- REFRESH ACTIVITY LOG ---------------- #

def refresh_activity():

    load_activity_log()

    app.after(
        3000,
        refresh_activity
    )

#------------------DASHBOARD LABELS----------------#

encrypted_label = tk.Label(
    dashboard_frame,
    text="Files Encrypted: 0",
    fg="#22d3ee",
    bg="#111827",
    font=("Consolas", 11, "bold")
)

encrypted_label.pack(
    anchor="w",
    padx=10,
    pady=5
)

decrypted_label = tk.Label(
    dashboard_frame,
    text="Files Decrypted: 0",
    fg="#22c55e",
    bg="#111827",
    font=("Consolas", 11, "bold")
)

decrypted_label.pack(
    anchor="w",
    padx=10,
    pady=5
)

activity_label = tk.Label(
    dashboard_frame,
    text="Last Activity: None",
    fg="#facc15",
    bg="#111827",
    font=("Consolas", 11)
)

activity_label.pack(
    anchor="w",
    padx=10,
    pady=5
)


#----------------- DASHBOARD REFRESH FUNCTION ---------------- #

def refresh_dashboard():

    stats = get_stats()

    encrypted_label.config(
        text=f"Files Encrypted: {stats['encrypted']}"
    )

    decrypted_label.config(
        text=f"Files Decrypted: {stats['decrypted']}"
    )

    activity_label.config(
        text=f"Last Activity: {stats['last_activity']}"
    )

#----------------Drag & Drop Encryption Zone----------------#

drop_frame = tk.Label(
    app,
    text="📂 DROP FILE HERE TO ENCRYPT",
    width=45,
    height=5,
    bg="#111827",
    fg="#22d3ee",
    font=("Consolas", 13, "bold"),
    relief="ridge",
    bd=3
)

drop_frame.pack(pady=15)

#----------------Drag & Drop Decryption Zone----------------#

decrypt_frame = tk.Label(
    app,
    text="🔓 DROP .ENC FILE HERE TO DECRYPT",
    width=45,
    height=5,
    bg="#111827",
    fg="#22c55e",
    font=("Consolas", 13, "bold"),
    relief="ridge",
    bd=3
)

decrypt_frame.pack(pady=10)

#----------------- INPUT ENTRY ---------------- #

entry = tk.Entry(
    app,
    width=60,
    bg="#111827",
    fg="#ffffff",
    insertbackground="white",
    font=("Consolas", 11)
)

entry.pack(pady=15)

#----------------- OUTPUT TERMINAL ---------------- #

output = tk.Text(
    app,
    width=95,
    height=12,
    bg="#0f172a",
    fg="#22c55e",
    font=("Consolas", 10)
)

output.pack(pady=10)

#----------------- LOG FUNCTION ---------------- #

def log(text):

    output.insert(
        tk.END,
        text + "\n"
    )

    output.see(tk.END)

#----------------- FILE TYPE VALIDATION ---------------- #

ALLOWED_EXTENSIONS = (
    ".txt",
    ".pdf",
    ".png",
    ".jpg",
    ".jpeg"
)

#----------------- FILE ENCRYPTION ---------------- #

def drop(event):

    filepath = event.data.strip("{}")

    extension = os.path.splitext(
        filepath
    )[1].lower()

    if extension not in ALLOWED_EXTENSIONS:

        messagebox.showerror(
            "Unsupported File",
            "Only TXT, PDF, PNG, JPG files are allowed."
        )

        return

    filename = os.path.basename(filepath)

    filesize = round(
        os.path.getsize(filepath) / 1024,
        2
    )

    log(
        f"[DETECTED]\n"
        f"File: {filename}\n"
        f"Type: {extension}\n"
        f"Size: {filesize} KB"
    )

    encrypted = encrypt_file(filepath)

    update_encryption(filename)

    refresh_dashboard()

    log_action(
     f"Encrypted {filename}"
    )

#----------------- FILE DECRYPTION ---------------- #

def decrypt_drop(event):

    filepath = event.data.strip("{}")

    if not filepath.endswith(".enc"):

        messagebox.showerror(
            "Invalid File",
            "Only .enc files are allowed."
        )

        return

    result = decrypt_file(filepath)

    filename = os.path.basename(filepath)

    update_decryption(filename)
    refresh_dashboard()

    log_action(
        f"Decrypted {filepath}"
    )

#----------------- REGISTER DRAG & DROP ---------------- #

drop_frame.drop_target_register(
    DND_FILES
)

drop_frame.dnd_bind(
    "<<Drop>>",
    drop
)

decrypt_frame.drop_target_register(
    DND_FILES
)

decrypt_frame.dnd_bind(
    "<<Drop>>",
    decrypt_drop
)

#-----------------TEXT ENCRYPTION FUNCTION---------------- #

def aes_encrypt():

    data = entry.get()

    result = encrypt_aes(data)

    log(
        "[AES ENCRYPTED]\n" +
        result
    )


def aes_decrypt():

    data = entry.get()

    result = decrypt_aes(data)

    log(
        "[AES DECRYPTED]\n" +
        result
    )


def hash_text():

    data = entry.get()

    result = sha256_hash(data)

    log(
        "[SHA256 HASH]\n" +
        result
    )

# ----------------- BROWSE BUTTONS ---------------- #

def browse_file():

    filepath = filedialog.askopenfilename()

    if filepath:

        encrypted = encrypt_file(filepath)

        log(
            f"[SUCCESS]\n"
            f"Encrypted:\n{encrypted}"
        )

#-----------------BUTTONS---------------- #

btn_style = {
    "font": ("Consolas", 10),
    "width": 25,
    "relief": "flat"
}

tk.Button(
    app,
    text="AES ENCRYPT",
    command=aes_encrypt,
    bg="#8b5cf6",
    fg="white",
    **btn_style
).pack(pady=5)

tk.Button(
    app,
    text="AES DECRYPT",
    command=aes_decrypt,
    bg="#3b82f6",
    fg="white",
    **btn_style
).pack(pady=5)

tk.Button(
    app,
    text="SHA256 HASH",
    command=hash_text,
    bg="#22c55e",
    fg="white",
    **btn_style
).pack(pady=5)

tk.Button(
    app,
    text="BROWSE FILE",
    command=browse_file,
    bg="#22d3ee",
    fg="black",
    **btn_style
).pack(pady=5)

tk.Button(
    activity_frame,
    text="CLEAR LOGS",
    command=clear_logs,
    bg="#ef4444",
    fg="white",
    font=("Consolas", 10)
).pack(
    pady=5
)

tk.Button(
    activity_frame,
    text="EXPORT LOGS",
    command=export_logs,
    bg="#3b82f6",
    fg="white",
    font=("Consolas", 10)
).pack(
    pady=5
)

#--------------------- SCAN EFFECT ---------------- #

scan_label = tk.Label(
    app,
    text="",
    fg="#8b5cf6",
    bg="#0b0f14",
    font=("Consolas", 10)
)

scan_label.pack(pady=10)

scan_text = (
    ">>> INITIALIZING CRYPTO MODULE..."
)

def scan_animation(index=0):

    if index < len(scan_text):

        scan_label.config(
            text=scan_text[:index]
        )

        app.after(
            80,
            scan_animation,
            index + 1
        )

    else:

        app.after(
            1000,
            lambda: scan_animation(0)
        )

scan_animation()

refresh_dashboard()

refresh_activity()

#----------------RUN THE APPLICATION---------------- #

app.mainloop()

#---------------------- END OF GUI CODE --------------------- #