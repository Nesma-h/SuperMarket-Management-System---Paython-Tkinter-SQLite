import tkinter as tk
from tkinter import messagebox
import sqlite3
import subprocess
import json
import sys
import os
db_path = os.path.join(os.path.dirname(__file__), "supermarket.db")
conn = sqlite3.connect(db_path)

# ---------------------- CENTER WINDOW FUNCTION ----------------------
def center_window(win, width, height):
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))
    win.geometry(f"{width}x{height}+{x}+{y}")

# ---------------------- LOGIN FUNCTION ----------------------
def login():
    email = entry_email.get()
    password = entry_password.get()

    if email == "" or password == "" or email == "Enter your email" or password == "Enter your password":
        messagebox.showwarning("Input Error", "Please fill in all fields")
        return


    c = conn.cursor()

    c.execute("SELECT * FROM users WHERE email=?", (email,))
    result = c.fetchone()

    if not result:
        conn.close()
        res = messagebox.askyesno("Account Not Found", "Email not registered. Would you like to Sign Up?")
        if res:
            root.destroy()
            subprocess.Popen([sys.executable, "signup.py"])
            return

    c.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
    result = c.fetchone()
    conn.close()

    if result:
        user_data = {"name": result[1], "email": result[2]}
        if remember_var.get() == 1:
            with open("current_user.json", "w") as f:
                json.dump(user_data, f)

        messagebox.showinfo("Success", "Login successful!")
        root.destroy()
        subprocess.Popen([sys.executable, "dashboard.py"])

    else:
        retry = messagebox.askretrycancel("Login Failed", "Incorrect password. Would you like to try again?")
        if not retry:
            root.destroy()

# ---------------------- TOGGLE PASSWORD ----------------------
def toggle_password():
    show = entry_password.cget('show') == ''
    entry_password.config(show='*' if show else '')
    btn_toggle.config(text="👁 Show Password" if show else "🙈 Hide Password")

# --------------------------  HOVER  -------------------------------
def add_hover_effect(button, normal_color, hover_color):
    button.bind("<Enter>", lambda e: button.config(bg=hover_color))
    button.bind("<Leave>", lambda e: button.config(bg=normal_color))

# ---------------------- PLACEHOLDER ENTRY FUNCTION ----------------------
def create_placeholder_entry(parent, row, label_text, placeholder, show=False):
    tk.Label(parent, text=label_text, bg="#e8f5e9", font=('Arial', 13, 'bold')).grid(
        row=row * 2, column=0, columnspan=2, pady=(10, 0))

    entry = tk.Entry(parent, font=('Arial', 10), fg="gray25", bg="#ffffff")
    entry.insert(0, placeholder)

    def on_focus_in(e):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black", show="*" if show else "")

    def on_focus_out(e):
        if entry.get() == "":
            entry.insert(0, placeholder)
            entry.config(fg="gray25", show="")

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    entry.grid(row=row * 2 + 1, column=0, columnspan=2, padx=80, pady=4, sticky="ew")
    return entry

# ---------------------- FORGOT PASSWORD ----------------------
def forgot_password():
    def update_password():
        email = email_entry.get()
        new_pass = new_pass_entry.get()
        confirm_pass = confirm_pass_entry.get()

        if email == "" or new_pass == "" or confirm_pass == "":
            messagebox.showwarning("Error", "Please fill in all fields")
            return

        if new_pass != confirm_pass:
            messagebox.showerror("Error", "Passwords do not match")
            return

        conn = sqlite3.connect("supermarket.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE email=?", (email,))
        result = c.fetchone()

        if not result:
            messagebox.showerror("Error", "Email not found")
            conn.close()
            return

        c.execute("UPDATE users SET password=? WHERE email=?", (new_pass, email))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Password updated successfully")
        forgot_win.destroy()

    forgot_win = tk.Toplevel(root)
    forgot_win.title("Reset Password")
    center_window(forgot_win, 400, 300)
    forgot_win.configure(bg="#e8f5e9")

    tk.Label(forgot_win, text="Reset Password", font=('Arial', 14, 'bold'), bg="#e8f5e9").pack(pady=10)

    tk.Label(forgot_win, text="Email", bg="#e8f5e9").pack()
    email_entry = tk.Entry(forgot_win, font=('Arial', 11))
    email_entry.pack(pady=5)

    tk.Label(forgot_win, text="New Password", bg="#e8f5e9").pack()
    new_pass_entry = tk.Entry(forgot_win, font=('Arial', 11), show="*")
    new_pass_entry.pack(pady=5)

    tk.Label(forgot_win, text="Confirm Password", bg="#e8f5e9").pack()
    confirm_pass_entry = tk.Entry(forgot_win, font=('Arial', 11), show="*")
    confirm_pass_entry.pack(pady=5)

    tk.Button(forgot_win, text="Update Password", bg="#388e3c", fg="white",
              font=('Arial', 10, 'bold'), cursor="hand2", command=update_password).pack(pady=15)

# ---------------------- GUI SETUP ----------------------
root = tk.Tk()
root.title("Login - Fresh Market")
center_window(root, 450, 500)
root.configure(bg="#5eb462")
root.resizable(False, False)

# Header
header = tk.Label(root, text="🔐 Log In to Fresh Market", bg="#5eb462", fg="white",
                  font=('Arial', 16, 'bold'), pady=10)
header.pack(fill="x", pady=(10, 5))

# Main Frame
main_frame = tk.Frame(root, bg="#e8f5e9")
main_frame.pack(fill="both", expand=True, pady=10)
main_frame.columnconfigure((0, 1), weight=1)

# Entries with placeholders
entry_email = create_placeholder_entry(main_frame, 0, "Email Address", "Enter your email")
entry_password = create_placeholder_entry(main_frame, 1, "Password", "Enter your password", show=True)

# Remember Me checkbox (Centered)
remember_var = tk.IntVar()
checkbox = tk.Checkbutton(main_frame, text="Remember Me", variable=remember_var, bg="#e8f5e9", font=('Arial', 10))
checkbox.grid(row=4, column=0, columnspan=2, pady=(3, 5))

# Toggle Button
btn_toggle = tk.Button(main_frame, text="👁 Show Password", command=toggle_password,
                       bg="#2e7d32", fg="white", font=('Arial', 10, 'bold'),
                       width=25, height=1, cursor="hand2")
btn_toggle.grid(row=5, column=0, columnspan=2, pady=10)
add_hover_effect(btn_toggle, "#2e7d32", "#388e3c")

# Login Button
btn_login = tk.Button(main_frame, text="🔐 Log In", command=login,
                      bg="#2e7d32", fg="white", font=('Arial', 10, 'bold'),
                      width=25, height=1, cursor="hand2")
btn_login.grid(row=6, column=0, columnspan=2, pady=10)
add_hover_effect(btn_login, "#2e7d32", "#388e3c")

# Forgot Password
btn_forgot = tk.Button(main_frame, text="🔁 Forgot Password?", command=forgot_password,
                       bg="#2e7d32", fg="white", font=('Arial', 10, 'bold'),
                       width=25, height=1, cursor="hand2")
btn_forgot.grid(row=7, column=0, columnspan=2, pady=10)
add_hover_effect(btn_forgot, "#2e7d32", "#388e3c")

root.mainloop()
