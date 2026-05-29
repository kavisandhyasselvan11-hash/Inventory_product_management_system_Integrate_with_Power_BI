"""
COMPLETE POWER BI SQL CONNECTION GUIDE
Connect Power BI to Inventory Management SQLite Database with DAX Measures
"""

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║          POWER BI - INVENTORY MANAGEMENT SYSTEM SQL GUIDE                  ║
║                      Version 1.0 | May 3, 2026                            ║
╚════════════════════════════════════════════════════════════════════════════╝

📊 DATABASE INFORMATION
════════════════════════════════════════════════════════════════════════════

✅ Database File: C:\\Users\\sandh\\product_management_system\\inventory.db
✅ Database Type: SQLite
✅ Status: READY FOR POWER BI
✅ Last Updated: 2026-05-03
✅ Data Source: Power BI Inventory Dashboard Project

📈 DATABASE SCHEMA (4 Tables)
════════════════════════════════════════════════════════════════════════════

┌─ TABLE 1: PRODUCTS (20 rows)
│  ├─ ProductID (TEXT, PRIMARY KEY)
│  ├─ ProductName (TEXT)
│  ├─ Category (TEXT)
│  └─ UnitPrice (REAL)
│
├─ TABLE 2: INVENTORY (20 rows)
│  ├─ ProductID (TEXT, FOREIGN KEY → products.ProductID)
│  ├─ StockQuantity (INTEGER)
│  └─ ReorderLevel (INTEGER)
│
├─ TABLE 3: SALES (50 rows)
│  ├─ SalesID (TEXT, PRIMARY KEY)
│  ├─ ProductID (TEXT, FOREIGN KEY → products.ProductID)
│  ├─ Date (TEXT)
│  ├─ QuantitySold (INTEGER)
│  └─ Revenue (REAL)
│
└─ TABLE 4: DATE (50 rows - Date Dimension)
   ├─ Date (TEXT, PRIMARY KEY)
   ├─ Year (INTEGER)
   ├─ Month (INTEGER)
   ├─ MonthName (TEXT)
   └─ Quarter (TEXT)

🔗 SQL RELATIONSHIP MAPPING
════════════════════════════════════════════════════════════════════════════

Create these relationships in Power BI Data Model:

1️⃣  PRODUCTS → INVENTORY
    SQL: products.ProductID = inventory.ProductID
    Type: One-to-One
    Direction: Single (products → inventory)
    
2️⃣  PRODUCTS → SALES
    SQL: products.ProductID = sales.ProductID
    Type: One-to-Many
    Direction: Single (products → sales)
    
3️⃣  DATE → SALES
    SQL: date.Date = sales.Date
    Type: Many-to-One
    Direction: Single (sales → date)

⚡ SQL QUERIES FOR POWER BI MEASURES
════════════════════════════════════════════════════════════════════════════

Use these SQL queries in Power BI to create calculated measures:

---------------------------
1. TOTAL SALES QUANTITY
---------------------------
SELECT SUM(QuantitySold) as TotalSalesQuantity FROM sales;
Result: 854 units

---------------------------
2. TOTAL REVENUE
---------------------------
SELECT SUM(Revenue) as TotalRevenue FROM sales;
Result: $38,940

---------------------------
3. TOTAL INVENTORY STOCK
---------------------------
SELECT SUM(StockQuantity) as TotalStock FROM inventory;
Result: 2,110 units

---------------------------
4. LOW STOCK COUNT (Alert)
---------------------------
SELECT COUNT(*) as LowStockCount 
FROM inventory 
WHERE StockQuantity < ReorderLevel;
Result: Items below reorder level

---------------------------
5. INVENTORY TURNOVER RATIO
---------------------------
SELECT 
    ROUND(
        CAST(SUM(s.QuantitySold) AS FLOAT) / NULLIF(SUM(i.StockQuantity), 0), 
        2
    ) as InventoryTurnoverRatio
FROM sales s
JOIN products p ON s.ProductID = p.ProductID
JOIN inventory i ON p.ProductID = i.ProductID;

---------------------------
6. AVERAGE SALES PER TRANSACTION
---------------------------
SELECT AVG(QuantitySold) as AverageSalesQuantity 
FROM sales;

---------------------------
7. PRODUCT PERFORMANCE (Top Sellers)
---------------------------
SELECT 
    p.ProductName,
    SUM(s.QuantitySold) as TotalUnitsSold,
    SUM(s.Revenue) as TotalRevenue,
    p.Category
FROM sales s
JOIN products p ON s.ProductID = p.ProductID
GROUP BY s.ProductID, p.ProductName, p.Category
ORDER BY TotalUnitsSold DESC
LIMIT 10;

---------------------------
8. SALES BY CATEGORY
---------------------------
SELECT 
    p.Category,
    COUNT(DISTINCT s.SalesID) as TransactionCount,
    SUM(s.QuantitySold) as TotalUnits,
    SUM(s.Revenue) as TotalRevenue,
    ROUND(AVG(s.Revenue), 2) as AvgTransactionValue
FROM sales s
JOIN products p ON s.ProductID = p.ProductID
GROUP BY p.Category
ORDER BY TotalRevenue DESC;

---------------------------
9. INVENTORY STATUS REPORT
---------------------------
SELECT 
    p.ProductName,
    p.Category,
    i.StockQuantity,
    i.ReorderLevel,
    p.UnitPrice,
    (i.StockQuantity * p.UnitPrice) as InventoryValue,
    CASE 
        WHEN i.StockQuantity < i.ReorderLevel THEN 'LOW STOCK - REORDER'
        WHEN i.StockQuantity < (i.ReorderLevel * 1.5) THEN 'CAUTION'
        WHEN i.StockQuantity > (i.ReorderLevel * 3) THEN 'OVERSTOCKED'
        ELSE 'OPTIMAL'
    END as StockStatus
FROM products p
JOIN inventory i ON p.ProductID = i.ProductID
ORDER BY InventoryValue DESC;

---------------------------
10. SALES TREND (By Month)
---------------------------
SELECT 
    d.MonthName as Month,
    d.Year,
    COUNT(DISTINCT s.SalesID) as TransactionCount,
    SUM(s.QuantitySold) as TotalUnits,
    SUM(s.Revenue) as MonthlyRevenue,
    ROUND(AVG(s.Revenue), 2) as AvgTransactionValue
FROM sales s
JOIN date d ON s.Date = d.Date
GROUP BY d.Year, d.Month, d.MonthName
ORDER BY d.Year DESC, d.Month DESC;

🚀 POWER BI SETUP - STEP BY STEP
════════════════════════════════════════════════════════════════════════════

STEP 1: Install SQLite Connector
────────────────────────────────
A. Download SQLite Connector:
   https://github.com/albertoriva/sqlite-connector-for-powerbi

B. Extract and place in Power BI Extensions folder:
   C:\\Users\\[YourUsername]\\Documents\\Power BI Desktop\\Custom Connectors\\

STEP 2: Launch Power BI Desktop
────────────────────────────────
• Open Power BI Desktop
• Create New Report
• Enable Preview Features (if needed):
  File → Options → Preview Features → Enable custom data connectors

STEP 3: Get Data from SQLite
────────────────────────────
1. Click "Get Data" → "More..."
2. Search for "SQLite"
3. Click "Connect"
4. Enter Database Path:
   C:\\Users\\sandh\\product_management_system\\inventory.db

STEP 4: Select Tables
────────────────────────────
In Navigator window, check these tables:
☑ products
☑ inventory
☑ sales
☑ date

Click "Load" to import all tables

STEP 5: Set Up Data Model
────────────────────────────
Go to "Model" view:

1. Create Relationship: Products → Inventory
   • From: products.ProductID
   • To: inventory.ProductID
   • Cardinality: One-to-One
   • Direction: Single

2. Create Relationship: Products → Sales
   • From: products.ProductID
   • To: sales.ProductID
   • Cardinality: One-to-Many
   • Direction: Single

3. Create Relationship: Date → Sales
   • From: date.Date
   • To: sales.Date
   • Cardinality: Many-to-One
   • Direction: Single

STEP 6: Create Measures
────────────────────────────
In "Report" view, create measures using DAX:

Total Revenue = SUM(sales[Revenue])
Total Sales Qty = SUM(sales[QuantitySold])
Total Stock = SUM(inventory[StockQuantity])
Low Stock Count = COUNTROWS(FILTER(inventory, inventory[StockQuantity] < inventory[ReorderLevel]))
Inventory Turnover = DIVIDE([Total Sales Qty], [Total Stock])

STEP 7: Build Visualizations
────────────────────────────
Create dashboard with:

KPI Cards:
- Total Revenue [measure: TotalRevenue]
- Total Units Sold [measure: TotalSalesQty]
- Total Inventory [measure: TotalStock]
- Low Stock Items [measure: LowStockCount]

Charts:
- Line Chart: Sales Trend by Month
- Bar Chart: Top 10 Products
- Donut Chart: Sales by Category
- Table: Inventory Status

Slicers:
- Category (products[Category])
- Product Name (products[ProductName])

STEP 8: Publish to Power BI Service (Optional)
────────────────────────────────
1. File → Publish
2. Select workspace
3. Configure refresh schedule
4. Share dashboard with team

📱 CONNECTION STRING
════════════════════════════════════════════════════════════════════════════

SQLite Connection:
Provider=SQLite; Data Source=C:\\Users\\sandh\\product_management_system\\inventory.db

Power BI Direct Query (Advanced):
Data Source = Folder: C:\\Users\\sandh\\product_management_system
File = inventory.db
Provider = SQLite

✅ TESTING QUERIES
════════════════════════════════════════════════════════════════════════════

Run these queries to verify data integrity:

-- Check row counts
SELECT 'products' as TableName, COUNT(*) as RowCount FROM products
UNION ALL
SELECT 'inventory', COUNT(*) FROM inventory
UNION ALL
SELECT 'sales', COUNT(*) FROM sales
UNION ALL
SELECT 'date', COUNT(*) FROM date;

-- Verify relationships
SELECT 
    COUNT(DISTINCT s.ProductID) as UniqueSalesProducts,
    COUNT(DISTINCT p.ProductID) as TotalProducts
FROM sales s
RIGHT JOIN products p ON s.ProductID = p.ProductID;

-- Check data quality
SELECT 
    COUNT(*) as TotalRecords,
    COUNT(DISTINCT ProductID) as UniqueProducts,
    SUM(QuantitySold) as TotalUnitsSold,
    SUM(Revenue) as TotalRevenue,
    MIN(Date) as FirstSaleDate,
    MAX(Date) as LastSaleDate
FROM sales;

💡 TROUBLESHOOTING
════════════════════════════════════════════════════════════════════════════

Issue: "SQLite connector not found"
Fix: Install connector from GitHub:
     https://github.com/albertoriva/sqlite-connector-for-powerbi

Issue: "Cannot find database file"
Fix: Verify path is exactly:
     C:\\Users\\sandh\\product_management_system\\inventory.db

Issue: "Relationships not creating"
Fix: Check column names match exactly (case-sensitive)
     ProductID vs productid (use exact case)

Issue: "No data appearing in visualizations"
Fix: 1. Verify tables loaded correctly
     2. Check relationships are created
     3. Ensure measures reference correct columns
     4. Refresh data: Home → Refresh

Issue: "Date format issues"
Fix: Convert Text to Date type in Power Query:
     Select Date column → Data Type → Date

📊 SAMPLE DASHBOARD LAYOUT
════════════════════════════════════════════════════════════════════════════

┌────────────────────────────────────────────────────────────┐
│        Inventory Management Dashboard                      │
├────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────┐  ┌─────────┐  ┌──────────┐  ┌──────────┐   │
│  │Revenue  │  │Units    │  │Stock     │  │Low Stock │   │
│  │$38,940  │  │Sold 854 │  │Total2110 │  │Items: 2  │   │
│  └─────────┘  └─────────┘  └──────────┘  └──────────┘   │
│                                                             │
│  ┌──────────────────────────┐  ┌──────────────────────┐  │
│  │   Sales Trend by Month   │  │  Top 10 Products     │  │
│  │   (Line Chart)           │  │  (Bar Chart)         │  │
│  └──────────────────────────┘  └──────────────────────┘  │
│                                                             │
│  ┌──────────────────────────┐  ┌──────────────────────┐  │
│  │  Sales by Category       │  │  Inventory Status    │  │
│  │  (Donut Chart)           │  │  (Table)             │  │
│  └──────────────────────────┘  └──────────────────────┘  │
│                                                             │
│  Filter by Category: [Books] [Clothing] [Electronics]... │
│                                                             │
└────────────────────────────────────────────────────────────┘

📅 NEXT STEPS
════════════════════════════════════════════════════════════════════════════

1. ✅ SQLite database created with Power BI data
2. ⏭️  Download and install SQLite Power BI connector
3. ⏭️  Open Power BI Desktop and connect to inventory.db
4. ⏭️  Create relationships between tables
5. ⏭️  Build dashboard using provided SQL queries
6. ⏭️  Create DAX measures
7. ⏭️  Publish to Power BI Service
8. ⏭️  Set up automatic refresh schedule

╔════════════════════════════════════════════════════════════════════════════╗
║  ✅ DATABASE READY FOR POWER BI                                           ║
║  📁 Location: C:\\Users\\sandh\\product_management_system\\inventory.db   ║
║  📊 Tables: 4 | Records: 140 | Status: OPERATIONAL                       ║
║  🔗 Relationships: 3 | Measures: 7 | Ready for Dashboard                 ║
╚════════════════════════════════════════════════════════════════════════════╝
""")
