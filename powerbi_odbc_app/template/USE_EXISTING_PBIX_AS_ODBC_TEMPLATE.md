# Use The Existing PBIX As The ODBC Template

Template copy:

`C:\Users\sandh\product_management_system\powerbi_odbc_app\template\Inventory_Control_Management_ODBC_Template.pbix`

ODBC DSN already created and tested:

`ProductManagementInventory`

SQLite database:

`C:\Users\sandh\product_management_system\inventory.db`

## Recommended Power BI Desktop Steps

1. Open `Inventory_Control_Management_ODBC_Template.pbix` in Power BI Desktop.
2. Immediately use **File > Save As** and save your working report as:
   `Inventory_Control_Management_ODBC.pbix`
3. Go to **Home > Transform data**.
4. If existing queries appear, open each table query and replace its source with the matching ODBC query from:
   `C:\Users\sandh\product_management_system\powerbi_odbc_app\queries\InventoryManagement_ODBC_Queries.pq`
5. If existing queries do not appear, use **New Source > ODBC**, choose DSN `ProductManagementInventory`, and load:
   - `products`
   - `inventory`
   - `sales`
   - `date`
6. Keep table names exactly lowercase: `products`, `inventory`, `sales`, `date`.
7. Confirm these columns exist:
   - `products`: `ProductID`, `ProductName`, `Category`, `UnitPrice`
   - `inventory`: `ProductID`, `StockQuantity`, `ReorderLevel`
   - `sales`: `SalesID`, `ProductID`, `Date`, `QuantitySold`, `Revenue`
   - `date`: `Date`, `Year`, `Month`, `MonthName`, `Quarter`
8. In **Model view**, confirm relationships:
   - `products[ProductID]` -> `inventory[ProductID]`
   - `products[ProductID]` -> `sales[ProductID]`
   - `date[Date]` -> `sales[Date]`
9. Add or verify the measures from:
   `C:\Users\sandh\product_management_system\powerbi_odbc_app\dax\InventoryManagement_Measures.dax`
10. Click **Refresh**. The report should now use SQLite through ODBC.

## Why This Is Manual

The existing `.pbix` can be copied and used as a visual/report template, but this file stores its model in Power BI's packaged binary format. Rewriting that model outside Power BI Desktop is not safe. The reliable path is to open the template in Power BI Desktop and rebind the data source to the ODBC DSN.
