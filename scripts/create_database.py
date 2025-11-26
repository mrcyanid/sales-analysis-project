import sqlite3 
import os 
 
db_path = os.path.join('..', 'data', 'sales_data.db') 
 
conn = sqlite3.connect(db_path) 
cursor = conn.cursor() 
 
cursor.execute(''' 
CREATE TABLE products ( 
    product_id INTEGER PRIMARY KEY, 
    product_name TEXT, 
    category TEXT, 
    price REAL 
) 
''') 
 
cursor.execute(''' 
CREATE TABLE sales ( 
    sale_id INTEGER PRIMARY KEY, 
    product_id INTEGER, 
    sale_date DATE, 
    quantity INTEGER, 
    customer_id INTEGER 
) 
''') 
 
cursor.execute(''' 
CREATE TABLE customers ( 
    customer_id INTEGER PRIMARY KEY, 
    customer_name TEXT, 
    region TEXT, 
    email TEXT 
) 
''') 
 
conn.commit() 
conn.close() 
 
print("SUCCESS! Database created!") 
print("Check the 'data' folder for sales_data.db file") 
input("Press Enter to close...") 
