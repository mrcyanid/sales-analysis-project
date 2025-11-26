import pandas as pd 
import sqlite3 
import os 
 
def export_to_excel(): 
    db_path = os.path.join('..', 'data', 'sales_data.db') 
    conn = sqlite3.connect(db_path) 
 
               p.price, s.quantity, (s.quantity * p.price) as total_amount, 
               c.customer_name, c.region 
        FROM sales s 
        JOIN products p ON s.product_id = p.product_id 
        JOIN customers c ON s.customer_id = c.customer_id 
 
    df = pd.read_sql_query(query, conn) 
 
    export_path = os.path.join('..', 'exports', 'sales_report.xlsx') 
 
    with pd.ExcelWriter(export_path, engine='openpyxl') as writer: 
        df.to_excel(writer, sheet_name='Sales Data', index=False) 
 
    conn.close() 
    print("Excel file created successfully!") 
    print("Location: exports/sales_report.xlsx") 
 
if __name__ == "__main__": 
    export_to_excel() 
    input("Press Enter to close...") 
