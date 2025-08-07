import tkinter as tk
from tkinter import messagebox
import sqlite3
import os
import sys
import subprocess

# ------------------  Database setup  -------------------
db_path = os.path.join(os.path.dirname(__file__), "supermarket.db")
conn = sqlite3.connect(db_path)

cur = conn.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL
    )
''')
conn.commit()

# ----------- Add product function --------------
def add_product():
    name = entry_name.get().strip()
    price = entry_price.get().strip()

    if name == "Enter product name":
        name = ""
    if price == "Enter price in EGP":
        price = ""

    if not name or not price:
        messagebox.showwarning("⚠️ Missing Info", "Please fill in all fields.")
        return

    try:
        price = float(price)
    except:
        messagebox.showerror("❌ Invalid Price", "Price must be a number.")
        return

    cur.execute("SELECT * FROM products WHERE LOWER(name) = LOWER(?)", (name,))
    existing_product = cur.fetchone()

    if existing_product:
        messagebox.showwarning("⚠️ Exists", f"Product '{name}' already exists in the database.")
        return

    cur.execute("INSERT INTO products (name, price) VALUES (?, ?)", (name, price))
    conn.commit()
    messagebox.showinfo("✅ Success", f"Product '{name}' added successfully!")
    reset_entries()

# ------------------- Placeholder handlers -----------------
def clear_placeholder(event, entry, placeholder):
    if entry.get() == placeholder:
        entry.delete(0, tk.END)
        entry.config(fg="black")

def add_placeholder(event, entry, placeholder):
    if entry.get().strip() == "":
        entry.insert(0, placeholder)
        entry.config(fg="gray")

def reset_entries():
    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_name.insert(0, "Enter product name")
    entry_price.insert(0, "Enter price in EGP")
    entry_name.config(fg="gray")
    entry_price.config(fg="gray")

# -------------------- Hover effect for buttons ------------------
def add_hover_effect(button, normal_color, hover_color):
    button.bind("<Enter>", lambda e: button.config(bg=hover_color))
    button.bind("<Leave>", lambda e: button.config(bg=normal_color))

# Go back to dashboard
def go_back():
    root.destroy()
    subprocess.Popen([sys.executable, "dashboard.py"])

# -------- GUI Window --------
root = tk.Tk()
window_width, window_height = 450, 500
screen_width, screen_height = root.winfo_screenwidth(), root.winfo_screenheight()
position_x = int((screen_width - window_width) / 2)
position_y = int((screen_height - window_height) / 2)
root.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")
root.configure(bg="#e8f5e9")
root.title("➕ Add New Product")

# -------- Header Frame --------
title_frame = tk.Frame(root, bg="#5eb462")
title_frame.pack(fill="x", side="top") 

title = tk.Label(title_frame, text="➕ Add New Product",
                 font=('Arial', 16, 'bold'),
                 bg="#5eb462", fg="white")
title.pack(pady=(10, 15))  # Adjust top spacing

# 🛒 Cart icon in the center
cart_icon = tk.Label(root, text="🛒", font=("Arial", 70), bg="#e8f5e9")
cart_icon.pack(pady=(0, 10))  # Add bottom spacing under icon

# -------- Main Content Frame --------
main_frame = tk.Frame(root, bg="#e8f5e9")
main_frame.pack(expand=True, pady=(0, 50))

# -------------------- Product name input -------------------
entry_name_label = tk.Label(main_frame, text="Product Name:", font=('Arial', 12, 'bold'), anchor="w")
entry_name_label.pack(pady=(0, 5), anchor="w")
entry_name = tk.Entry(main_frame, font=('Arial', 11), width=30, relief="groove", fg="gray")
entry_name.insert(0, "Enter product name")
entry_name.bind("<FocusIn>", lambda event: clear_placeholder(event, entry_name, "Enter product name"))
entry_name.bind("<FocusOut>", lambda event: add_placeholder(event, entry_name, "Enter product name"))
entry_name.pack(pady=(0, 10))

# ----------------------- Product price input ----------------------
entry_price_label = tk.Label(main_frame, text="Product Price :", font=('Arial', 12, 'bold'), anchor="w")
entry_price_label.pack(pady=(0, 5), anchor="w")
entry_price = tk.Entry(main_frame, font=('Arial', 11), width=30, relief="groove", fg="gray")
entry_price.insert(0, "Enter price in EGP")
entry_price.bind("<FocusIn>", lambda event: clear_placeholder(event, entry_price, "Enter price in EGP"))
entry_price.bind("<FocusOut>", lambda event: add_placeholder(event, entry_price, "Enter price in EGP"))
entry_price.pack(pady=(0, 10))

# -------- Buttons Frame --------
btn_frame = tk.Frame(main_frame)
btn_frame.pack(pady=20)

add_btn = tk.Button(btn_frame, text="Add Product", 
                    font=('Arial', 10, 'bold'), 
                    bg="#2e7d32", fg="white", width=20, 
                    height=1, command=add_product, cursor="hand2")
add_btn.pack(pady=10)
add_hover_effect(add_btn, "#2e7d32", "#388e3c")

back_btn = tk.Button(btn_frame, text="⬅️ Back to Dashboard",
                     font=('Arial', 10, 'bold'),
                     bg="#607d8b", fg="white", width=20,
                     height=1, command=go_back, cursor="hand2")
back_btn.pack(pady=5)
add_hover_effect(back_btn, "#607d8b", "#455a64")

# -------- Run App --------
root.resizable(False, False)
root.mainloop()
