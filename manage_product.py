import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import subprocess
import sys
import os

# Path to the database
db_path = os.path.join(os.path.dirname(__file__), "supermarket.db")

# ---------------------- FUNCTIONS ----------------------
def load_products():
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", "end", values=row)
    update_product_count()

def delete_product():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("⚠ No Selection", "Please select a product to delete.")
        return
    item = tree.item(selected_item[0])
    product_id = item['values'][0]

    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this product?")
    if confirm:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("DELETE FROM products WHERE id=?", (product_id,))
        conn.commit()
        conn.close()
        load_products()
        messagebox.showinfo("✅ Deleted", "Product deleted successfully.")

def edit_product():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("⚠ No Selection", "Please select a product to edit.")
        return

    item = tree.item(selected_item[0])
    product_id, name, price = item['values']

    edit_window = tk.Toplevel(root)
    edit_window.title("✏ Edit Product")
    edit_window.geometry("350x250")
    edit_window.configure(bg="#e8f5e9")

    tk.Label(edit_window, text="Edit Product", font=("Arial", 14, "bold"), bg="#e8f5e9").pack(pady=10)

    tk.Label(edit_window, text="Name:", bg="#e8f5e9", font=("Arial", 12)).pack()
    name_entry = tk.Entry(edit_window, font=("Arial", 11))
    name_entry.insert(0, name)
    name_entry.pack(pady=5)

    tk.Label(edit_window, text="Price:", bg="#e8f5e9", font=("Arial", 12)).pack()
    price_entry = tk.Entry(edit_window, font=("Arial", 11))
    price_entry.insert(0, price)
    price_entry.pack(pady=5)

    def save_changes():
        new_name = name_entry.get()
        new_price = price_entry.get()
        if not new_name or not new_price:
            messagebox.showwarning("⚠ Input Error", "Please fill out all fields.")
            return
        try:
            new_price = float(new_price)
        except:
            messagebox.showerror("❌ Error", "Price must be a number.")
            return

        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("UPDATE products SET name=?, price=? WHERE id=?", (new_name, new_price, product_id))
        conn.commit()
        conn.close()
        load_products()
        messagebox.showinfo("✅ Updated", "Product updated successfully.")
        edit_window.destroy()

    save_btn = tk.Button(edit_window, text="💾 Save Changes", command=save_changes,
                         bg="#388e3c", fg="white", font=("Arial", 10, "bold"), width=20, cursor="hand2")
    save_btn.pack(pady=15)
    add_hover_effect(save_btn, "#388e3c", "#4caf50")

def search_product():
    search_term = search_var.get().lower()
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE LOWER(name) LIKE ?", ('%' + search_term + '%',))
    rows = cur.fetchall()
    conn.close()

    if not rows:
        answer = messagebox.askyesno("Product Not Found", "Product not found. Do you want to add it?")
        if answer:
            subprocess.Popen([sys.executable, "addProducts.py"])
        update_product_count()
        return

    for row in rows:
        tree.insert("", "end", values=row)
    update_product_count()

def add_hover_effect(widget, normal_color, hover_color):
    widget.bind("<Enter>", lambda e: widget.config(bg=hover_color))
    widget.bind("<Leave>", lambda e: widget.config(bg=normal_color))

def update_product_count():
    count = len(tree.get_children())
    product_count_label.config(text=f"🧮 Total Products: {count}")

# ---------------------- MAIN UI ----------------------
root = tk.Tk()
root.title("📦 Manage Products")

window_width, window_height = 850, 600
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
position_x = int((screen_width - window_width) / 2)
position_y = int((screen_height - window_height) / 2)
root.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")
root.configure(bg="#e8f5e9")

# Header
tk.Label(root, text="📦 Manage Products", font=("Helvetica", 20, "bold"),
         bg="#5eb462", fg="white", pady=10).pack(fill="x")

# Search Bar
search_frame = tk.Frame(root, bg="#e8f5e9")
search_frame.pack(pady=(15, 0))

search_var = tk.StringVar()
search_entry = tk.Entry(search_frame, textvariable=search_var, font=("Arial", 11), width=25, fg="grey")
search_entry.insert(0, "🔍 Search for a product")

def on_entry_click(event):
    if search_entry.get() == "🔍 Search for a product":
        search_entry.delete(0, tk.END)
        search_entry.config(fg="black")

def on_focus_out(event):
    if not search_entry.get():
        search_entry.insert(0, "🔍 Search for a product")
        search_entry.config(fg="grey")

search_entry.bind("<FocusIn>", on_entry_click)
search_entry.bind("<FocusOut>", on_focus_out)

search_entry.pack(side="left", padx=(10, 5))

btn_search = tk.Button(search_frame, text="🔍", command=search_product,
                       bg="#2e7d32", fg="white", font=("Arial", 10 , "bold"),
                       width=3, cursor="hand2")
btn_search.pack(side="left", padx=(0, 8))
add_hover_effect(btn_search, "#2e7d32", "#388e3c")

# Treeview
columns = ("ID", "Name", "Price")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=180)
tree.pack(pady=20, fill="both", expand=True)

# Total Products Label
product_count_label = tk.Label(root, text="", bg="#e8f5e9", font=("Arial", 11, "bold"), fg="#2e7d32")
product_count_label.pack()

# Buttons
button_frame = tk.Frame(root, bg="#e8f5e9")
button_frame.pack(pady=10)

btn_edit = tk.Button(button_frame, text="✏ Edit", command=edit_product,
                     bg="#388e3c", fg="white", font=("Arial", 10, "bold"),
                     width=15, cursor="hand2")
btn_edit.pack(pady=5)
add_hover_effect(btn_edit, "#388e3c", "#4caf50")

btn_delete = tk.Button(button_frame, text="🗑 Delete", command=delete_product,
                       bg="#ef5350", fg="white", font=("Arial", 10, "bold"),
                       width=15, cursor="hand2")
btn_delete.pack(pady=5)
add_hover_effect(btn_delete, "#ef5350", "#c62828")

btn_back = tk.Button(root, text="⬅ Back to Dashboard",
                     command=lambda: (subprocess.Popen([sys.executable, "dashboard.py"]), root.destroy()),
                     bg="#607d8b", fg="white", font=("Arial", 11),
                     width=28, cursor="hand2")
btn_back.pack(pady=(10, 15))
add_hover_effect(btn_back, "#607d8b", "#455a64")

# Load data initially
load_products()
root.mainloop()