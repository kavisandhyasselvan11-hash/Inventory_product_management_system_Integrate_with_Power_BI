# 🎯 POWER BI QUICK START GUIDE

## ⚡ Fast Track to Power BI Connection (15 minutes)

### Database Ready ✅
- **Location**: `C:\Users\sandh\product_management_system\inventory.db`
- **Type**: SQLite with 4 tables (20 products, 20 inventory items, 50 sales, date dimension)
- **Size**: 36 KB
- **Status**: Fully operational and tested

---

## Step 1: Download SQLite Connector (2 min)

1. Go to: https://github.com/albertoriva/sqlite-connector-for-powerbi
2. Download the `.mez` file
3. Extract and place in: `C:\Users\[YourUsername]\Documents\Power BI Desktop\Custom Connectors\`
4. Restart Power BI Desktop

---

## Step 2: Connect to Database (3 min)

1. **Open Power BI Desktop**
2. Click **"Get Data"** → **"More..."**
3. Search **"SQLite"** → Click **"Connect"**
4. Enter path: `C:\Users\sandh\product_management_system\inventory.db`
5. Click **"OK"**

---

## Step 3: Load Tables (2 min)

In Navigator window, check these:
- ☑ `products` (20 rows)
- ☑ `inventory` (20 rows)
- ☑ `sales` (50 rows)
- ☑ `date` (50 rows)

Click **"Load"**

---

## Step 4: Create Relationships (3 min)

Go to **"Model"** view and create:

1. **Products → Inventory**
   - From: `products[ProductID]`
   - To: `inventory[ProductID]`
   - Type: One-to-One

2. **Products → Sales**
   - From: `products[ProductID]`
   - To: `sales[ProductID]`
   - Type: One-to-Many

3. **Date → Sales**
   - From: `date[Date]`
   - To: `sales[Date]`
   - Type: Many-to-One

---

## Step 5: Create Measures (3 min)

In Report view, Home → **New Measure**, add:

```
Total Revenue = SUM(sales[Revenue])
Total Sales Qty = SUM(sales[QuantitySold])
Total Stock = SUM(inventory[StockQuantity])
Low Stock Count = COUNTROWS(FILTER(inventory, inventory[StockQuantity] < inventory[ReorderLevel]))
Inventory Turnover = DIVIDE([Total Sales Qty], [Total Stock])
```

---

## Step 6: Build Dashboard (5 min)

### KPI Cards (Top Row)
- Create 5 Card visuals using the 5 measures above

### Line Chart - Sales Trend
- Axis: `date[Date]`
- Values: `[Total Revenue]`

### Bar Chart - Top Products
- Axis: `products[ProductName]`
- Values: `[Total Sales Qty]`

### Donut Chart - Sales by Category
- Legend: `products[Category]`
- Values: `[Total Revenue]`

### Table - Inventory Status
- Fields: `ProductName`, `StockQuantity`, `ReorderLevel`

### Slicers
- Add `products[Category]` slicer
- Add `products[ProductName]` slicer

---

## Key SQL Queries for Reference

### Total Products
```sql
SELECT COUNT(*) as TotalProducts FROM products;
```

### Top Selling Products
```sql
SELECT 
    p.ProductName,
    SUM(s.QuantitySold) as TotalSold,
    SUM(s.Revenue) as Revenue
FROM sales s
JOIN products p ON s.ProductID = p.ProductID
GROUP BY s.ProductID, p.ProductName
ORDER BY TotalSold DESC;
```

### Sales by Category
```sql
SELECT 
    p.Category,
    SUM(s.QuantitySold) as Units,
    SUM(s.Revenue) as Revenue
FROM sales s
JOIN products p ON s.ProductID = p.ProductID
GROUP BY p.Category
ORDER BY Revenue DESC;
```

### Inventory Status
```sql
SELECT 
    p.ProductName,
    i.StockQuantity,
    i.ReorderLevel,
    CASE 
        WHEN i.StockQuantity < i.ReorderLevel THEN 'LOW'
        ELSE 'OK'
    END as Status
FROM products p
JOIN inventory i ON p.ProductID = i.ProductID
ORDER BY i.StockQuantity;
```

---

## 🚀 All Metrics Summary

| Metric | Value |
|--------|-------|
| **Total Revenue** | $38,940 |
| **Units Sold** | 854 |
| **Total Inventory** | 2,110 units |
| **Low Stock Items** | 2 products |
| **Inventory Turnover** | 0.40 |
| **Product Categories** | 5 (Books, Clothing, Electronics, Furniture, Toys) |
| **Date Range** | 2023-01-15 to 2023-12-01 |

---

## ❓ Troubleshooting

| Problem | Solution |
|---------|----------|
| SQLite not found | Download connector from GitHub URL above |
| Database file not found | Check exact path: `C:\Users\sandh\product_management_system\inventory.db` |
| No tables appear | Restart Power BI Desktop after installing connector |
| Relationships not working | Verify column names (case-sensitive): ProductID, Date |
| Date showing as text | Select column → Data Type → Date |
| Measures not showing | Ensure created in correct view, check formula syntax |

---

## 📊 Dashboard Preview

```
┌─────────────────────────────────────────────────┐
│    Inventory Management Dashboard               │
├─────────────────────────────────────────────────┤
│                                                 │
│  [Revenue]  [Units Sold]  [Stock]  [Low Stock]│
│   $38,940      854         2,110      2        │
│                                                 │
│  ┌─────────────────┐  ┌──────────────────┐   │
│  │ Sales Trend     │  │ Top 10 Products  │   │
│  │ (Line Chart)    │  │ (Bar Chart)      │   │
│  └─────────────────┘  └──────────────────┘   │
│                                                 │
│  ┌─────────────────┐  ┌──────────────────┐   │
│  │ By Category     │  │ Inventory Status │   │
│  │ (Donut Chart)   │  │ (Table)          │   │
│  └─────────────────┘  └──────────────────┘   │
│                                                 │
│  Filter: [Category ▼]  [Product ▼]            │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## ✅ System Status

```
✅ Streamlit App         Running on http://localhost:8501
✅ SQLite Database      36 KB, 140 rows, 4 tables
✅ Data Tables          Products, Inventory, Sales, Date
✅ SQL Queries          10+ examples ready
✅ Power BI Schema      Star schema with relationships defined
✅ DAX Measures         5 key measures defined
✅ Dashboard Ready      All components prepared
```

---

## 🔗 Important Links

- **Database**: `C:\Users\sandh\product_management_system\inventory.db`
- **SQLite Connector**: https://github.com/albertoriva/sqlite-connector-for-powerbi
- **Full Guide**: Run `python POWER_BI_SQL_COMPLETE_GUIDE.py`
- **Test Suite**: Run `python test_all.py`

---

**Time to Connect: 15 minutes | Status: ✅ READY**
