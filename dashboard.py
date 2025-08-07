import tkinter as tk
import json
import subprocess
import sys
from tkinter import messagebox

# ---------------- Main Window -------------------
dashboard = tk.Tk()
dashboard.title("🛒 Supermarket System - Dashboard")

def center_window(win, width, height):
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))
    win.geometry(f"{width}x{height}+{x}+{y}")

center_window(dashboard, 950, 580)
dashboard.configure(bg="#e8f5e9")

# ---------------- Title Background -------------------
title_frame = tk.Frame(dashboard, bg="#5eb462")
title_frame.pack(fill="x")

# ---------------- Welcome Message -------------------
try:
    with open("current_user.json", "r") as f:
        user_data = json.load(f)
        username = user_data.get("name", "User")
except:
    username = "User"

welcome_label = tk.Label(dashboard, text=f"👋 Welcome, {username}!",
                         font=("Helvetica", 16, "bold"),
                         bg="#e8f5e9", fg="#2e7d32")
welcome_label.pack(pady=(15, 5))

title = tk.Label(title_frame, text="Supermarket Management",
                 font=("Helvetica", 26, "bold"),
                 bg="#5eb462", fg="#FFFFFF")
title.pack(pady=20)

# ---------------- Actions -------------------
def open_sell_page():
    dashboard.quit()
    subprocess.Popen([sys.executable, "sells.py"])
    

def open_add_product():
    dashboard.destroy()
    subprocess.Popen([sys.executable, "addProducts.py"])


def view_products():
    dashboard.destroy()
    messagebox.showinfo("View Products", "Here we will view all products.")
    subprocess.Popen([sys.executable, "manage_product.py"])

def logout():
    if messagebox.askyesno("Logout", "Are you sure you want to Logout?"):
        dashboard.destroy()
        subprocess.Popen([sys.executable, "startup.py"])

def exit_app():
    if messagebox.askyesno("Exit", "Are you sure you want to exit the app?"):
        dashboard.quit()

# ---------------- Button Frame -------------------
btn_frame = tk.Frame(dashboard, bg="#e8f5e9")
btn_frame.pack(pady=20)

btn_style = {
    "width": 25,
    "height": 2,
    "font": ("Helvetica", 13, "bold"),
    "bd": 0,
    "relief": "ridge",
    "cursor": "hand2",
    "fg": "white"
}

def add_hover_effect(button, normal_color, hover_color):
    button.bind("<Enter>", lambda e: button.config(bg=hover_color))
    button.bind("<Leave>", lambda e: button.config(bg=normal_color))

# ---------------- Buttons -------------------
btn_sell = tk.Button(btn_frame, text="🛒 Start Selling", bg="#2e7d32", command=open_sell_page, **btn_style)
btn_sell.pack(pady=12)
add_hover_effect(btn_sell, "#2e7d32", "#388e3c")

btn_add = tk.Button(btn_frame, text="➕ Add New Product", bg="#388e3c", command=open_add_product, **btn_style)
btn_add.pack(pady=12)
add_hover_effect(btn_add, "#388e3c", "#43a047")

btn_view = tk.Button(btn_frame, text="📦 View Products", bg="#4caf50", command=view_products, **btn_style)
btn_view.pack(pady=12)
add_hover_effect(btn_view, "#4caf50", "#66bb6a")

btn_logout = tk.Button(btn_frame, text="🚪 Logout", bg="#60ad5e", command=logout, **btn_style)
btn_logout.pack(pady=12)
add_hover_effect(btn_logout, "#60ad5e", "#81c784")

btn_exit = tk.Button(btn_frame, text="❌ Exit", bg="#ef5350", command=exit_app, **btn_style)
btn_exit.pack(pady=12)
add_hover_effect(btn_exit, "#ef5350", "#c62828")

dashboard.resizable(False, False)
dashboard.mainloop()
