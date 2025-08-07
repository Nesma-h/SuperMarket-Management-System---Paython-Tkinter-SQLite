import sqlite3

# Connect to database (or create it if it doesn't exist)
conn = sqlite3.connect('supermarket.db')
c = conn.cursor()

# Create users table
c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

# Create products table
c.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    price REAL NOT NULL
)
""")

# Initial list of products
initial_products = [
    ("Baladi Bread", 2),
    ("Toast Bread", 15),
    ("Croissant", 12),
    ("Fino Bread", 3),
    ("Roumy Cheese (kg)", 140),
    ("Feta Cheese (pack)", 25),
    ("Yogurt (cup)", 5),
    ("Milk (1L)", 18),
    ("Chicken Breast (kg)", 90),
    ("Beef Minced (kg)", 180),
    ("Sausages (pack)", 45),
    ("Burger Patties (4pcs)", 60),
    ("Coca Cola (Can)", 12),
    ("Mango Juice (1L)", 22),
    ("Bottled Water (1.5L)", 6),
    ("Tea Bags (25pcs)", 25),
    ("Chipsy Small", 5),
    ("Galaxy Chocolate", 20),
    ("Molto Croissant", 7),
    ("Oreo (pack)", 15),
    ("Rice (1kg)", 27),
    ("Pasta (pack)", 16),
    ("Sugar (1kg)", 23),
    ("Tuna (Can)", 27),
    ("Tomato Paste (jar)", 14),
    ("Fairy Liquid (small)", 22),
    ("Clorox (Litre)", 18),
    ("Tissues (Box)", 25),
    ("Dettol Spray", 65),
    ("Tomato", 5.00),
    ("Banana", 7.50),
    ("Milk", 15.00),
    ("Cheese", 30.00),
    ("Bread", 3.00),
    ("Water Bottle", 6.00),
    ("Chicken", 50.00)
]

# Insert initial products, ignoring duplicates
try:
    c.executemany("INSERT OR IGNORE INTO products (name, price) VALUES (?, ?)", initial_products)
    print("✅ Products inserted (new ones only).")
except Exception as e:
    print("❌ Error inserting products:", e)

# Save changes and close the connection
conn.commit()
conn.close()
print("✅ Database setup complete.")
