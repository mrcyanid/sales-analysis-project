import pandas as pd
import sqlite3
import os

def create_excel():
    # Database path
    db_path = os.path.join('..', 'data', 'sales_data.db')
    
    # Connect to database
    conn = sqlite3.connect(db_path)
    
    # SQL query
    query = """
    SELECT 
        s.sale_id, 
        s.sale_date, 
        p.product_name, 
        p.category, 
        p.price, 
        s.quantity, 
        (s.quantity * p.price) as total_amount,
        c.customer_name, 
        c.region
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    JOIN customers c ON s.customer_id = c.customer_id
    ORDER BY s.sale_date DESC
    """
    
    # Get data
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # Create exports folder if it doesn't exist
    export_folder = os.path.join('..', 'exports')
    if not os.path.exists(export_folder):
        os.makedirs(export_folder)
    
    # Save to Excel
    export_path = os.path.join(export_folder, 'sales_report.xlsx')
    df.to_excel(export_path, index=False)
    
    print("SUCCESS! Excel file created!")
    print(f"File saved at: {export_path}")
    print("You can now use this in Power BI!")
    
    # Keep window open
    input("Press Enter to close...")

if __name__ == "__main__":
    create_excel()