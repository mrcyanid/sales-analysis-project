import sqlite3 
import os 
import pandas as pd 
 
def run_analysis(): 
    db_path = os.path.join('..', 'data', 'sales_data.db') 
    conn = sqlite3.connect(db_path) 
 
    print("=== SALES DASHBOARD ===") 
    print("=" * 50) 
 
    # 1. Total Revenue 
    query1 = "SELECT SUM(s.quantity * p.price) as total_revenue FROM sales s JOIN products p ON s.product_id = p.product_id" 
    revenue = pd.read_sql_query(query1, conn) 
    print(f"TOTAL REVENUE: ${revenue['total_revenue'][0]:,.2f}") 
 
    # 2. Total Sales 
    query2 = "SELECT COUNT(*) as total_sales FROM sales" 
    sales_count = pd.read_sql_query(query2, conn) 
    print(f"TOTAL SALES: {sales_count['total_sales'][0]}") 
 
    # 3. Sales by Category 
    query3 = "SELECT p.category, SUM(s.quantity * p.price) as revenue FROM sales s JOIN products p ON s.product_id = p.product_id GROUP BY p.category ORDER BY revenue DESC" 
    print() 
    print("REVENUE BY CATEGORY:") 
    categories = pd.read_sql_query(query3, conn) 
    print(categories) 
 
    # 4. Top Products 
    query4 = "SELECT p.product_name, SUM(s.quantity) as units_sold, SUM(s.quantity * p.price) as revenue FROM sales s JOIN products p ON s.product_id = p.product_id GROUP BY p.product_name ORDER BY revenue DESC LIMIT 5" 
    print() 
    print("TOP 5 PRODUCTS:") 
    top_products = pd.read_sql_query(query4, conn) 
    print(top_products) 
 
    conn.close() 
 
if __name__ == "__main__": 
    run_analysis() 
    input("Press Enter to close...") 
