import sqlite3 
import os 
 
def export_to_excel(): 
    db_path = os.path.join('..', 'data', 'sales_data.db') 
    conn = sqlite3.connect(db_path) 
 
    # Main sales data 
        SELECT s.sale_id, s.sale_date, p.product_name, p.category, 
               p.price, s.quantity, (s.quantity * p.price) as total_amount, 
               c.customer_name, c.region 
        FROM sales s 
        JOIN products p ON s.product_id = p.product_id 
        JOIN customers c ON s.customer_id = c.customer_id 
        ORDER BY s.sale_date DESC 
 
    main_df = pd.read_sql_query(main_query, conn) 
 
    # Summary data 
        SELECT p.category, COUNT(s.sale_id) as total_orders, 
               SUM(s.quantity) as total_quantity, 
               SUM(s.quantity * p.price) as total_revenue 
        FROM sales s 
        JOIN products p ON s.product_id = p.product_id 
        GROUP BY p.category 
        ORDER BY total_revenue DESC 
 
    summary_df = pd.read_sql_query(summary_query, conn) 
 
    # Create Excel file 
    export_path = os.path.join('..', 'exports', 'sales_report.xlsx') 
 
    with pd.ExcelWriter(export_path, engine='openpyxl') as writer: 
        main_df.to_excel(writer, sheet_name='Sales Details', index=False) 
        summary_df.to_excel(writer, sheet_name='Summary', index=False) 
 
    conn.close() 
    print("Excel file created successfully!") 
    print("Check the 'exports' folder for sales_report.xlsx") 
 
if __name__ == "__main__": 
    export_to_excel() 
    input("Press Enter to close...") 
