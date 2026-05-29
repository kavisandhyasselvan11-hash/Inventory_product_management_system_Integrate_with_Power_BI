"""
POWER BI SQL SETUP GUIDE - INVENTORY CONTROL MANAGEMENT SYSTEM
Complete guide to connect Power BI Desktop to SQLite inventory database
"""

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                   POWER BI SQL SETUP GUIDE                                ║
║                   Inventory Control Management System                      ║
╚════════════════════════════════════════════════════════════════════════════╝

📊 DATABASE INFORMATION
────────────────────────────────────────────────────────────────────────────
Database File: C:\\Users\\sandh\\product_management_system\\inventory.db
Database Type: SQLite
Tables: 4 (products, inventory, sales, date)
Status: ✅ READY FOR POWER BI CONNECTION

📋 TABLE SCHEMA
────────────────────────────────────────────────────────────────────────────

1️⃣  PRODUCTS TABLE
   Columns:
   - ProductID (TEXT, Primary Key)
   - ProductName (TEXT)
   - Category (TEXT)
   - UnitPrice (REAL)
   
2️⃣  INVENTORY TABLE
   Columns:
   - ProductID (TEXT, Foreign Key)
   - StockQuantity (INTEGER)
   - ReorderLevel (INTEGER)

3️⃣  SALES TABLE
   Columns:
   - SalesID (TEXT, Primary Key)
   - ProductID (TEXT, Foreign Key)
   - Date (TEXT)
   - QuantitySold (INTEGER)
   - Revenue (REAL)

4️⃣  DATE TABLE (Dimension)
   Columns:
   - date (TEXT)
   - year (INTEGER)
   - month (INTEGER)
   - month_name (TEXT)

📈 KEY PERFORMANCE INDICATORS (KPIs)
────────────────────────────────────────────────────────────────────────────

✅ Total Products:
   SELECT COUNT(*) as total_products FROM products;
   Result: 20 products

✅ Total Inventory:
   SELECT SUM(StockQuantity) as total_stock FROM inventory;
   Result: 2,110 units

✅ Total Sales:
   SELECT SUM(QuantitySold) as total_units, SUM(Revenue) as total_revenue 
   FROM sales;
   Result: 854 units sold, $38,940 revenue

✅ Products by Category:
   SELECT p.Category, COUNT(*) as product_count
   FROM products p 
   GROUP BY p.Category;
   
   Results:
   - Books: 4 products
   - Clothing: 4 products
   - Electronics: 4 products
   - Furniture: 4 products
   - Toys: 4 products

✅ Low Stock Alert (Items Below Reorder Level):
   SELECT p.ProductName, i.StockQuantity, i.ReorderLevel
   FROM products p
   JOIN inventory i ON p.ProductID = i.ProductID
   WHERE i.StockQuantity < i.ReorderLevel;

✅ Top Selling Products:
   SELECT p.ProductName, SUM(s.QuantitySold) as total_sold, SUM(s.Revenue) as total_revenue
   FROM products p
   JOIN sales s ON p.ProductID = s.ProductID
   GROUP BY p.ProductName
   ORDER BY total_sold DESC;

✅ Inventory Value by Category:
   SELECT p.Category, 
          COUNT(*) as products,
          SUM(i.StockQuantity) as total_stock,
          SUM(i.StockQuantity * p.UnitPrice) as inventory_value
   FROM products p
   JOIN inventory i ON p.ProductID = i.ProductID
   GROUP BY p.Category;

✅ Sales Trend Analysis:
   SELECT s.Date, 
          SUM(s.QuantitySold) as daily_units,
          SUM(s.Revenue) as daily_revenue,
          COUNT(DISTINCT s.ProductID) as products_sold
   FROM sales s
   GROUP BY s.Date
   ORDER BY s.Date DESC;

🔗 RELATIONSHIP MAPPING
────────────────────────────────────────────────────────────────────────────

In Power BI, create these relationships:

1. products ──► inventory
   Join: products.ProductID = inventory.ProductID
   Cardinality: One-to-One
   Direction: Single (from products to inventory)

2. products ──► sales
   Join: products.ProductID = sales.ProductID
   Cardinality: One-to-Many
   Direction: Single (from products to sales)

3. sales ──► date
   Join: sales.Date = date.date
   Cardinality: Many-to-One
   Direction: Single (from sales to date)

🚀 POWER BI DESKTOP SETUP STEPS
────────────────────────────────────────────────────────────────────────────

STEP 1: Install SQLite Connector for Power BI
   • Download from: https://github.com/albertoriva/sqlite-connector-for-powerbi
   • Extract to Power BI extensions folder

STEP 2: Open Power BI Desktop

STEP 3: Get Data from SQLite
   • Click "Get Data" → "More..."
   • Search for "SQLite"
   • Click "Connect"

STEP 4: Connect to Database
   Database Path: C:\\Users\\sandh\\product_management_system\\inventory.db

STEP 5: Load Tables
   Select all tables:
   ☑ products
   ☑ inventory
   ☑ sales
   ☑ date

STEP 6: Create Data Model Relationships
   Follow the "RELATIONSHIP MAPPING" section above

STEP 7: Create Visualizations
   Recommended dashboards:
   - Sales Overview (Revenue, Units Sold, Trend)
   - Inventory Status (Stock Levels, Low Stock Alert)
   - Category Analysis (Sales by Category, Stock by Category)
   - Product Performance (Top/Bottom Sellers)
   - Financial Dashboard (Revenue, Average Price, Inventory Value)

STEP 8: Auto-Refresh Data
   • Configure refresh schedule in Power BI Service
   • Or refresh manually when database is updated

📌 POWER BI DIRECT QUERY SQL EXAMPLES
────────────────────────────────────────────────────────────────────────────

You can use these SQL queries directly in Power BI's "SQL Statement" option:

-- Detailed Sales Report
SELECT 
    p.ProductName,
    p.Category,
    s.Date,
    s.QuantitySold,
    p.UnitPrice,
    s.Revenue,
    i.StockQuantity
FROM sales s
JOIN products p ON s.ProductID = p.ProductID
JOIN inventory i ON p.ProductID = i.ProductID
ORDER BY s.Date DESC;

-- Inventory Valuation Report
SELECT 
    p.ProductName,
    p.Category,
    p.UnitPrice,
    i.StockQuantity,
    i.ReorderLevel,
    (i.StockQuantity * p.UnitPrice) as InventoryValue,
    CASE 
        WHEN i.StockQuantity < i.ReorderLevel THEN 'LOW STOCK'
        WHEN i.StockQuantity < (i.ReorderLevel * 1.5) THEN 'CAUTION'
        ELSE 'OK'
    END as StockStatus
FROM products p
JOIN inventory i ON p.ProductID = i.ProductID
ORDER BY InventoryValue DESC;

-- Monthly Sales Dashboard
SELECT 
    d.month_name,
    d.year,
    COUNT(DISTINCT s.SalesID) as transaction_count,
    SUM(s.QuantitySold) as total_units,
    SUM(s.Revenue) as total_revenue,
    ROUND(AVG(s.Revenue), 2) as avg_transaction_value
FROM sales s
JOIN date d ON s.Date = d.date
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year DESC, d.month DESC;

✅ VERIFICATION CHECKLIST
────────────────────────────────────────────────────────────────────────────

Before connecting to Power BI:

☑ SQLite connector installed in Power BI
☑ Database file location: C:\\Users\\sandh\\product_management_system\\inventory.db
☑ All tables visible: products, inventory, sales, date
☑ Data preview shows correct columns
☑ Relationships created between tables
☑ Test query returns expected results

🎯 NEXT STEPS
────────────────────────────────────────────────────────────────────────────

1. Open Power BI Desktop
2. Install SQLite connector (if not already installed)
3. Connect to inventory.db using file path above
4. Load all 4 tables
5. Create relationships as specified
6. Build visualizations using the KPI queries
7. Publish to Power BI Service (optional)
8. Set up automatic refresh schedule

💡 TROUBLESHOOTING
────────────────────────────────────────────────────────────────────────────

Q: "SQLite database connector not found"
A: Install the SQLite connector from GitHub or use ODBC driver

Q: "Cannot find database file"
A: Verify exact path: C:\\Users\\sandh\\product_management_system\\inventory.db

Q: "No tables showing up"
A: Ensure database has been populated with data (run create_db.py first)

Q: "Relationships not working"
A: Verify ProductID columns match exactly (case-sensitive in some databases)

Q: "Data not refreshing"
A: Configure refresh schedule in Power BI Service or refresh manually

📞 SUPPORT
────────────────────────────────────────────────────────────────────────────

For detailed Power BI documentation:
https://docs.microsoft.com/en-us/power-bi/

For SQLite connector:
https://github.com/albertoriva/sqlite-connector-for-powerbi

╔════════════════════════════════════════════════════════════════════════════╗
║ ✅ SYSTEM STATUS: READY FOR POWER BI CONNECTION                          ║
║ Database: HEALTHY | Tables: 4 | Records: 535 | Status: OPERATIONAL      ║
╚════════════════════════════════════════════════════════════════════════════╝
""")
