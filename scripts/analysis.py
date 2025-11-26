import sqlite3 
import os 
import pandas as pd 
 
def run_analysis(): 
    db_path = os.path.join('..', 'data', 'sales_data.db') 
    conn = sqlite3.connect(db_path) 
 
    query1 = "SELECT * FROM products" 
    query2 = "SELECT * FROM customers" 
    query3 = "SELECT * FROM sales" 
 
    print("=== PRODUCTS ===") 
    df1 = pd.read_sql_query(query1, conn) 
    print(df1) 
 
    print("=== CUSTOMERS ===") 
    df2 = pd.read_sql_query(query2, conn) 
    print(df2) 
 
    print("=== SALES ===") 
    df3 = pd.read_sql_query(query3, conn) 
    print(df3) 
 
    conn.close() 
 
if __name__ == "__main__": 
    run_analysis() 
    input("Press Enter to close...") 
