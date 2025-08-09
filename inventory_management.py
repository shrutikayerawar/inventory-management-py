import sqlite3

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
)
""")
conn.commit()

def add_product(name, quantity, price):
    cursor.execute("INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)", (name, quantity, price))
    conn.commit()
    print(f"Product '{name}' added.")

def update_quantity(product_id, new_quantity):
    cursor.execute("UPDATE products SET quantity = ? WHERE id = ?", (new_quantity, product_id))
    conn.commit()
    print("Quantity updated.")

def view_all_products():
    cursor.execute("SELECT * FROM products")
    for row in cursor.fetchall():
        print(row)

def view_low_stock():
    cursor.execute("SELECT * FROM products WHERE quantity < 5")
    for row in cursor.fetchall():
        print(row)

while True:
    print("\n1. Add Product\n2. Update Quantity\n3. View All Products\n4. View Low Stock\n5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        quantity = int(input("Quantity: "))
        price = float(input("Price: "))
        add_product(name, quantity, price)

    elif choice == "2":
        product_id = int(input("Product ID: "))
        new_quantity = int(input("New Quantity: "))
        update_quantity(product_id, new_quantity)

    elif choice == "3":
        view_all_products()

    elif choice == "4":
        view_low_stock()

    elif choice == "5":
        break

    else:
        print("Invalid choice.")
        
conn.close()
