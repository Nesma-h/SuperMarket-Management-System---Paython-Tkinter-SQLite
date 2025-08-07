import tkinter as tk
import sys
import subprocess

# ----------- Open Pages -----------
def open_log():
    root.destroy()
    subprocess.Popen([sys.executable, "login.py"])

def open_signup():
    root.destroy()
    subprocess.Popen([sys.executable, "signup.py"])

# ----------- Window Setup -----------
root = tk.Tk()
root.title("🛍️ Smart Supermarket")

# Center the window on screen
window_width, window_height = 850, 600
screen_width, screen_height = root.winfo_screenwidth(), root.winfo_screenheight()
position_x = int((screen_width - window_width) / 2)
position_y = int((screen_height - window_height) / 2)
root.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")
root.configure(bg="#e8f5e9")

# ----------- Main Inner Frame -----------
content_frame = tk.Frame(root, bg="#e8f5e9")
content_frame.place(relx=0.5, rely=0.5, anchor="center")

# ----------- Main Header -----------
header = tk.Label(
    content_frame,
    text="🛒 Welcome to Fresh Supermarket 🛒",
    font=("Helvetica", 24, "bold"),
    fg="#2e7d32",
    bg="#e8f5e9"
)
header.pack(pady=20)

# ----------- Decorative Emojis -----------
separator = tk.Label(
    content_frame,
    text="🥬 🥦 🍏 🍅",
    font=("Helvetica", 20),
    bg="#e8f5e9",
    fg="#4caf50"
)
separator.pack(pady=8)

# ----------- Hover Effect for Buttons -----------
def on_enter(e):
    e.widget['bg'] = "#4caf50"

def on_leave(e):
    e.widget['bg'] = "#388e3c"

# ----------- Custom Styled Button -----------
def create_button(text, command):
    btn = tk.Button(
        content_frame,
        text=text,
        command=command,
        font=("Arial", 12, "bold"),
        bg="#388e3c",
        fg="white",
        activebackground="#2e7d32",
        width=25,
        height=1,
        bd=0,
        relief="flat",
        cursor="hand2"
    )
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn

# ----------- Action Buttons -----------
login_btn = create_button("🔐 Log In", open_log)
signup_btn = create_button("📝 Sign Up", open_signup)

login_btn.pack(pady=10)
signup_btn.pack(pady=10)

# ----------- Footer -----------
footer = tk.Label(
    content_frame,
    text="🍀 Natural. Fresh. Simple. 🍀",
    font=("Arial", 12),
    bg="#e8f5e9",
    fg="#2e7d32"
)
footer.pack(pady=20)

# ----------- Launch Window -----------
root.resizable(False, False)
root.mainloop()

