import tkinter as tk

root = tk.Tk()

root.title("CyberCrypt Initializing")
root.geometry("800x500")
root.configure(bg="#050816")
root.resizable(False, False)

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="CYBERCRYPT",
    font=("Consolas", 28, "bold"),
    fg="#22d3ee",
    bg="#050816"
)

title.pack(pady=40)

# ---------------- TERMINAL ---------------- #

terminal = tk.Text(
    root,
    bg="#0f172a",
    fg="#22c55e",
    font=("Consolas", 12),
    width=70,
    height=15,
    bd=0
)

terminal.pack(pady=20)

# ---------------- PROGRESS BAR ---------------- #

progress_frame = tk.Frame(
    root,
    bg="#111827",
    width=600,
    height=25
)

progress_frame.pack(pady=20)

progress_frame.pack_propagate(False)

progress_bar = tk.Frame(
    progress_frame,
    bg="#22d3ee",
    width=0
)

progress_bar.pack(
    side="left",
    fill="y"
)

# ---------------- LOADING TEXT ---------------- #

loading_steps = [
    "Initializing Crypto Engine...",
    "Loading AES Module...",
    "Loading SHA256 Module...",
    "Loading File Security Layer...",
    "Loading Activity Monitor...",
    "Loading Dashboard...",
    "Verifying Secure Environment...",
    "Access Granted..."
]

current_step = 0
current_width = 0

def animate_loading():

    global current_step
    global current_width

    if current_step < len(loading_steps):

        terminal.insert(
            tk.END,
            loading_steps[current_step] + "\n"
        )

        terminal.see(tk.END)

        current_step += 1

        current_width += 75

        progress_bar.config(
            width=current_width
        )

        root.after(
            800,
            animate_loading
        )

    else:

        root.after(
            1500,
            open_login
        )

# ---------------- OPEN LOGIN ---------------- #

def open_login():

    root.destroy()

    import login

animate_loading()

root.mainloop()