import sqlite3 
import os 
import random 
 
def insert_sample_data(): 
    db_path = os.path.join('..', 'data', 'sales_data.db') 
    conn = sqlite3.connect(db_path) 
    cursor = conn.cursor() 
 
    # Clear existing data 
    cursor.execute("DELETE FROM sales") 
    cursor.execute("DELETE FROM products") 
    cursor.execute("DELETE FROM customers") 
 
    products = [ 
        (1, 'Laptop', 'Electronics', 999.99), 
        (2, 'Smartphone', 'Electronics', 699.99), 
        (3, 'Desk Chair', 'Furniture', 199.99), 
        (4, 'Coffee Maker', 'Home Appliances', 89.99), 
        (5, 'Running Shoes', 'Sports', 129.99), 
        (6, 'Bookshelf', 'Furniture', 149.99), 
        (7, 'Headphones', 'Electronics', 199.99), 
        (8, 'Yoga Mat', 'Sports', 39.99) 
    ] 
 
    cursor.executemany('INSERT INTO products VALUES (?, ?, ?, ?)', products) 
 
    customers = [ 
        (1, 'John Smith', 'North', 'john@email.com'), 
        (2, 'Sarah Johnson', 'South', 'sarah@email.com'), 
        (3, 'Mike Brown', 'East', 'mike@email.com'), 
        (4, 'Emily Davis', 'West', 'emily@email.com'), 
        (5, 'David Wilson', 'North', 'david@email.com') 
    ] 
 
    cursor.executemany('INSERT INTO customers VALUES (?, ?, ?, ?)', customers) 
 
    sales_data = [] 
    sale_id = 1 
 
    for i in range(100): 
        product_id = random.randint(1, 8) 
        customer_id = random.randint(1, 5) 
        quantity = random.randint(1, 3) 
        # Simple dates - just use 2024 dates 
        month = random.randint(1, 12) 
        day = random.randint(1, 28) 
        sale_date = f"2024-{month:02d}-{day:02d}" 
        sales_data.append((sale_id, product_id, sale_date, quantity, customer_id)) 
        sale_id += 1 
 
    cursor.executemany('INSERT INTO sales VALUES (?, ?, ?, ?, ?)', sales_data) 
 
    conn.commit() 
    conn.close() 
    print("SUCCESS! Fixed data inserted with proper dates!") 
 
if __name__ == "__main__": 
    insert_sample_data() 
    input("Press Enter to close...") 
