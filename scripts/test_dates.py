import sqlite3 
import os 
import pandas as pd 
 
db_path = os.path.join('..', 'data', 'sales_data.db') 
conn = sqlite3.connect(db_path) 
 
query = "SELECT sale_id, sale_date, product_id, quantity FROM sales LIMIT 10" 
df = pd.read_sql_query(query, conn) 
print("=== FIRST 10 SALES WITH DATES ===") 
print(df) 
 
conn.close() 
input("Press Enter to close...") 
