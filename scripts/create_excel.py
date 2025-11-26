import pandas as pd
import sqlite3
import os

db_path = os.path.join('..', 'data', 'sales_data.db')
conn = sqlite3.connect(db_path)

query = SELECT s.sale_id, s.sale_date, p.product_name, p.category, p.price, s.quantity, (s.quantity * p.price) as total_amount, c.customer_name, c.region FROM sales s JOIN products p ON s.product_id = p.product_id JOIN customers c ON s.customer_id = c.customer_id

df = pd.read_sql_query(query, conn)
conn.close()

export_path = os.path.join('..', 'exports', 'sales_report.xlsx')
df.to_excel(export_path, index=False)

print("SUCCESS! Excel file created!")
print("Check exports folder for sales_report.xlsx")
input("Press Enter to close...")