# 🛒 Supermarket Management System – Python, Tkinter & SQLite

This is a simple yet functional **Supermarket Management System** built using **Python**, with a graphical user interface (GUI) using **Tkinter**, and a local database using **SQLite**.

The system allows users to add products to a shopping cart, calculate the total amount, and generate a detailed invoice. It's ideal for small-scale point-of-sale (POS) use cases or as a learning project. 

---

## ✅ Features

- Intuitive and user-friendly GUI (Tkinter)
- Product selection and dynamic cart management
- Real-time total price calculation
- Invoice generation with product summary
- Local SQLite database for persistent product storage
- Organized layout using frames and Treeview tables
- Functional separation across multiple modules (login, dashboard, etc.)

---

## 🧠 Technologies Used

| Technology   | Purpose                        |
|--------------|--------------------------------|
| Python 3     | Core programming language       |
| Tkinter      | GUI library for interface       |
| SQLite       | Lightweight database            |
| ttk.Treeview | Displaying data in table format |

---

## 📂 Project Structure

```bash
smart_supermarket/
├── addProducts.py       # Add/manage product items
├── login.py             # Login form for users
├── signup.py            # User registration
├── dashboard.py         # Main dashboard window
├── manage_product.py    # Product editing and management
├── sells.py             # Handles selling and invoices
├── setup_db.py          # Initializes and populates SQLite DB
├── startup.py           # Entry point to launch the app
├── supermarket.db       # SQLite database file
├── current_user.json    # Stores temporary login state
└── README.md            # Project documentation
