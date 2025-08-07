import tkinter as tk
from tkinter import messagebox
import sqlite3
import re
import sys
import json
import subprocess
import os
db_path = os.path.join(os.path.dirname(__file__), "supermarket.db")
conn = sqlite3.connect(db_path)
def center_window(win, width, height):
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))
    win.geometry(f"{width}x{height}+{x}+{y}")

# ---------------------- VALIDATION FUNCTIONS ----------------------
def is_valid_email(email):
    return "@" in email and "." in email

def is_strong_password(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    return True

# ---------------------- SIGNUP FUNCTION ----------------------
def signup():
    name = entry_name.get()
    email = entry_email.get()
    password = entry_password.get()
    confirm = entry_confirm.get()

    if name == "" or email == "" or password == "" or confirm == "":
        messagebox.showwarning("Input Error", "Please fill in all fields")
        return
    if not is_valid_email(email):
        messagebox.showwarning("Email Error", "Please enter a valid email")
        return
    if not is_strong_password(password):
        messagebox.showwarning("Password Error",
            "Password must be at least 8 characters and contain:\n- One uppercase letter\n- One lowercase letter\n- One digit")
        return
    if password != confirm:
        messagebox.showwarning("Password Mismatch", "Passwords do not match")
        return

    conn = sqlite3.connect(db_path)
    c = conn.cursor()

    try:
        c.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                  (name, email, password))
        conn.commit()
        # حفظ بيانات المستخدم في ملف JSON
        user_data = {"name": name, "email": email}
        with open("current_user.json", "w") as f:
            json.dump(user_data, f)

        messagebox.showinfo("Success", "Sign up successful!")
        root.destroy()
        subprocess.Popen([sys.executable, "dashboard.py"])
        
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Email already exists!")
    finally:
        conn.close()

# ---------------------- TOGGLE PASSWORD ----------------------
def toggle_password():
    show = entry_password.cget('show') == ''
    entry_password.config(show='*' if show else '')
    entry_confirm.config(show='*' if show else '')
    btn_toggle.config(text="👁 Show Password" if show else "🙈 Hide Password")

# ---------------------- PLACEHOLDER STYLE ----------------------
def create_entry(grid_row, label_text, placeholder, show=False):
    tk.Label(main_frame, text=label_text, bg="#e8f5e9", font=('Arial', 10, 'bold')).grid(row=grid_row*2, column=0, columnspan=2, pady=(10, 0))
    entry = tk.Entry(main_frame, font=('Arial', 11), fg="gray25", bg="#ffffff")
    entry.insert(0, placeholder)

    def on_click(e):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black", show='*' if show else '')

    def on_leave(e):
        if entry.get() == "":
            entry.insert(0, placeholder)
            entry.config(fg="gray25", show='')

    entry.bind("<FocusIn>", on_click)
    entry.bind("<FocusOut>", on_leave)
    entry.grid(row=grid_row*2+1, column=0, columnspan=2, padx=60, pady=4, sticky="ew")
    return entry

# ---------------------- CLEAR FORM ----------------------
def clear_form():
    for entry in [entry_name, entry_email, entry_password, entry_confirm]:
        entry.delete(0, tk.END)
    entry_name.insert(0, "Enter your full name")
    entry_email.insert(0, "Enter your email")
    entry_password.insert(0, "Enter your password")
    entry_confirm.insert(0, "Confirm your password")
    entry_name.config(fg="gray25")
    entry_email.config(fg="gray25")
    entry_password.config(fg="gray25", show='')
    entry_confirm.config(fg="gray25", show='')
    btn_toggle.config(text="👁 Show Password")

# ---------------------- HOVER EFFECT ----------------------
def on_enter(e):
    e.widget['bg'] = "#2e7d32"

def on_leave(e):
    e.widget['bg'] = "#388e3c"

# ---------------------- GUI SETUP ----------------------
root = tk.Tk()
root.title("Sign Up - Fresh Market")
center_window(root, 450, 550)
root.configure(bg="#5eb462")
root.columnconfigure(0, weight=1)

# Header
header = tk.Label(root, text="🛒  Welcome to Fresh Market  🛒", bg="#5eb462", fg="white",
                  font=('Arial', 16, 'bold'), pady=10)
header.pack(fill="x", pady=(10, 5))

# Main Frame
main_frame = tk.Frame(root, bg="#e8f5e9")
main_frame.pack(fill="both", expand=True, pady=10)
main_frame.columnconfigure((0,1), weight=1)

# Entries
entry_name = create_entry(0, "Full Name", "Enter your full name")
entry_email = create_entry(1, "Email Address", "Enter your email")
entry_password = create_entry(2, "Password", "Enter your password", show=True)
entry_confirm = create_entry(3, "Confirm Password", "Confirm your password", show=True)

# Toggle Button
btn_toggle = tk.Button(main_frame, text="👁 Show Password", command=toggle_password,
                       bg="#388e3c", fg="white", font=('Arial', 10, 'bold'), width=25, height=1, cursor="hand2")
btn_toggle.grid(row=8, column=0, columnspan=2, pady=10)
btn_toggle.bind("<Enter>", on_enter)
btn_toggle.bind("<Leave>", on_leave)

# Submit Button
btn_signup = tk.Button(main_frame, text="📝 Create Account", command=signup,
                       bg="#388e3c", fg="white", font=('Arial', 10, 'bold'), width=25, height=1, cursor="hand2")
btn_signup.grid(row=9, column=0, columnspan=2, pady=15)
btn_signup.bind("<Enter>", on_enter)
btn_signup.bind("<Leave>", on_leave)

root.resizable(False, False)
root.mainloop()
