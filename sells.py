import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import subprocess
import sys
import os 

db_path = os.path.join(os.path.dirname(__file__), "supermarket.db")

# ---------------------- FUNCTIONS ----------------------
def fetch_products():
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("SELECT name FROM products")
    items = [row[0] for row in c.fetchall()]
    conn.close()
    return items

def get_product_price(name):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("SELECT price FROM products WHERE name=?", (name,))
    result = c.fetchone()
    conn.close()
    return result[0] if result else 0

def add_to_cart():
    product = product_var.get()
    quantity = quantity_var.get()

    if not product or not quantity.isdigit():
        messagebox.showerror("Error", "Please select a product and enter a valid quantity.")
        return

    quantity = int(quantity)
    price = get_product_price(product)
    total = price * quantity

    cart.insert("", "end", values=(product, quantity, price, total))
    update_total()     
    
    product_menu.set("")       
    quantity_var.set("")  

def remove_selected():
    selected = cart.selection()
    if not selected:
        messagebox.showwarning("Warning", "No item selected.")
        return
    for item in selected:
        cart.delete(item)
    update_total()

def update_total():
    total = 0
    for child in cart.get_children():
        total += float(cart.item(child)['values'][3])
    total_label.config(text=f"Total: {total:.2f} EGP")

def generate_invoice():
    if not cart.get_children():
        messagebox.showinfo("Invoice", "No items in cart.")
        return

    cart_data = []
    for item in cart.get_children():
        values = cart.item(item)['values']
        cart_data.append(values)
    
    show_invoice_window(cart_data)


def go_to_dashboard():
    root.destroy()
    subprocess.Popen([sys.executable, "dashboard.py"])

def add_hover_effect(widget, normal_color, hover_color):
    widget.bind("<Enter>", lambda e: widget.config(bg=hover_color))
    widget.bind("<Leave>", lambda e: widget.config(bg=normal_color))

def open_add_product():
    subprocess.Popen([sys.executable, "add_product.py"])

def refresh_products():
    product_menu['values'] = fetch_products()

def search_product():
    keyword = search_var.get().strip().lower()
    products = fetch_products()
    matched = [p for p in products if keyword in p.lower()]

    if matched:
        product_menu.set(matched[0])
        messagebox.showinfo("Found", f"Product found: {matched[0]}")
    else:
        res = messagebox.askyesno("Not Found", "Product not found. Do you want to add it?")
        if res:
            open_add_product()
from datetime import datetime

def show_invoice_window(cart_data):
    invoice_win = tk.Toplevel(root)  # نافذة فرعية
    invoice_win.title("Invoice")
    window_width, window_height = 450, 550
    screen_width = invoice_win.winfo_screenwidth()
    screen_height = invoice_win.winfo_screenheight()
    position_x = int((screen_width - window_width) / 2)
    position_y = int((screen_height - window_height) / 2)
    invoice_win.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")
    invoice_win.configure(bg="#e8f5e9")

    # Header
    tk.Label(invoice_win, text="🧾 Supermarket Invoice", font=("Helvetica", 18, "bold"),
            bg="#e8f5e9", fg="#253647").pack(pady=10)

    # Date
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    tk.Label(invoice_win, text=f"Date: {date_str}", font=("Helvetica", 10),
            bg="#e8f5e9", fg="#5c5f5c").pack(pady=2)

    # Table
    table_frame = tk.Frame(invoice_win, bg="#fefefe")
    table_frame.pack(pady=10)

    tree = ttk.Treeview(table_frame, columns=("Product", "Quantity", "Price", "Total"), show="headings")
    tree.heading("Product", text="Product")
    tree.heading("Quantity", text="Quantity")
    tree.heading("Price", text="Unit Price")
    tree.heading("Total", text="Total")

    tree.column("Product", width=120)
    tree.column("Quantity", width=120, anchor="center")
    tree.column("Price", width=120, anchor="center")
    tree.column("Total", width=120, anchor="center")

    for item in cart_data:
        tree.insert("", "end", values=item)

    tree.pack()

    # Total
    total_amount = sum(float(item[3]) for item in cart_data)
    tk.Label(invoice_win, text=f"Total: {total_amount:.2f} EGP", font=("Helvetica", 14, "bold"),
            bg="#e8f5e9", fg="#27ae60").pack(pady=10)

    # Exit
    def close_invoice():
        invoice_win.destroy()
        cart.delete(*cart.get_children())  # Clear the cart
        update_total()                     # Reset total label

    btn_exit = tk.Button(invoice_win, text="Exit", command=close_invoice,
                        bg="#ef5350", fg="white", font=("Helvetica", 12), width=15, cursor="hand2")
    btn_exit.pack(pady=15)
    add_hover_effect(btn_exit, "#ef5350", "#c62828")


# ---------------------- UI SETUP ----------------------

root = tk.Tk()
root.title("🛒 Sell Products")

window_width, window_height = 850, 600
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
position_x = int((screen_width - window_width) / 2)
position_y = int((screen_height - window_height) / 2)
root.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")
root.configure(bg="#e8f5e9")

# ---------------------- TITLE ----------------------
title_frame = tk.Frame(root, bg="#5eb462")
title_frame.pack(fill="x")

title = tk.Label(title_frame, text="🛒 Sell Products", font=("Helvetica", 26, "bold"), bg="#5eb462", fg="#FFFFFF")
title.pack(pady=(10, 5))

# ---------------------- PRODUCT ENTRY ----------------------
frame_inputs = tk.Frame(root, bg="#e8f5e9")
frame_inputs.pack(pady=(20, 0))

tk.Label(frame_inputs, text="Product:", bg="#e8f5e9", font=("Arial", 10)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
product_var = tk.StringVar()
product_menu = ttk.Combobox(frame_inputs, textvariable=product_var, values=fetch_products(), state="readonly", width=28)
product_menu.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_inputs, text="Quantity:", bg="#e8f5e9", font=("Arial", 10)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
quantity_var = tk.StringVar()
quantity_entry = tk.Entry(frame_inputs, textvariable=quantity_var, width=31)
quantity_entry.grid(row=1, column=1, padx=5, pady=5, columnspan=3, sticky="w")

# ---------------------- SEARCH ----------------------
search_var = tk.StringVar()
tk.Label(frame_inputs, text=" Search Product:", bg="#e8f5e9", font=("Arial", 10)).grid(row=2, column=0, padx=5, pady=10, sticky="e")
search_entry = tk.Entry(frame_inputs, textvariable=search_var, width=31)
search_entry.grid(row=2, column=1, padx=5, pady=5)

btn_search = tk.Button(frame_inputs, text="🔍", command=search_product, bg="#5eb462", fg="white", font=("Arial", 9, "bold"))
btn_search.grid(row=2, column=3, padx=5)
add_hover_effect(btn_search, "#5eb462", "#72c874")

# ---------------------- BUTTONS ----------------------
frame_buttons = tk.Frame(root, bg="#e8f5e9")
frame_buttons.pack(pady=10)

btn_add = tk.Button(frame_buttons, text="➕ Add to Cart", bg="#2e7d32", fg="white", width=15, font=("Arial", 10, "bold"), command=add_to_cart, cursor="hand2")
btn_add.grid(row=0, column=0, padx=8)
add_hover_effect(btn_add, "#2e7d32", "#388e3c")

btn_remove = tk.Button(frame_buttons, text="🗑 Remove Selected", bg="#ef5350", fg="white", width=15, font=("Arial", 10, "bold"), command=remove_selected, cursor="hand2")
btn_remove.grid(row=0, column=1, padx=8)
add_hover_effect(btn_remove, "#ef5350", "#f77b72")

# ---------------------- CART TABLE ----------------------
cart = ttk.Treeview(root, columns=("Product", "Quantity", "Price", "Total"), show="headings", height=9)
for col in ("Product", "Quantity", "Price", "Total"):
    cart.heading(col, text=col)
    cart.column(col, anchor="center", width=120)
cart.pack(pady=10)

# ---------------------- TOTAL + INVOICE ----------------------
total_label = tk.Label(root, text="Total: 0.00 EGP", font=("Arial", 13, "bold"), fg="green", bg="#e8f5e9")
total_label.pack(pady=5)

btn_invoice = tk.Button(root, text="📄 Generate Invoice", bg="#2e7d32", fg="white", font=("Arial", 12), width=28, command=generate_invoice, cursor="hand2")
btn_invoice.pack(pady=10)
add_hover_effect(btn_invoice, "#2e7d32", "#388e3c")

# ---------------------- BACK BUTTON ----------------------
btn_back = tk.Button(root, text=" ⬅️ Back to Dashboard", bg="#607d8b", fg="white", font=("Arial", 11), width=28, command=go_to_dashboard, cursor="hand2")
btn_back.pack(pady=(0, 10))
add_hover_effect(btn_back, "#607d8b", "#455a64")

root.resizable(False, False)
root.mainloop()
