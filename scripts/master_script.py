import sqlite3 
import os 
import pandas as pd 
import random 
 
def run_complete_project(): 
    print("=== SALES ANALYSIS PROJECT ===") 
    print("Step 1: Checking database...") 
 
    db_path = os.path.join('..', 'data', 'sales_data.db') 
    conn = sqlite3.connect(db_path) 
 
    # Check total revenue 
    query = "SELECT SUM(s.quantity * p.price) as revenue FROM sales s JOIN products p ON s.product_id = p.product_id" 
    result = pd.read_sql_query(query, conn) 
 
    print(f"Current Total Revenue: ${result['revenue'][0]:,.2f}") 
 
    # Show quick stats 
    queries = { 
        'Total Products': "SELECT COUNT(*) FROM products", 
        'Total Customers': "SELECT COUNT(*) FROM customers", 
        'Total Sales': "SELECT COUNT(*) FROM sales", 
        'Top Category': "SELECT category FROM products p JOIN sales s ON p.product_id = s.product_id GROUP BY category ORDER BY SUM(s.quantity * p.price) DESC LIMIT 1" 
    } 
 
    for name, q in queries.items(): 
        result = pd.read_sql_query(q, conn) 
        print(f"{name}: {result.iloc[0,0]}") 
 
    conn.close() 
    print("Project is working perfectly!") 
 
if __name__ == "__main__": 
    run_complete_project() 
    input("Press Enter to close...") 
