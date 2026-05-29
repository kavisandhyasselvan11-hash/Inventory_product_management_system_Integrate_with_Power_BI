# Inventory Management Power BI ODBC App

This folder contains the Power BI integration assets for the Streamlit + SQLite product management system.

## Created Connection

- SQLite database: `C:\Users\sandh\product_management_system\inventory.db`
- ODBC DSN: `ProductManagementInventory`
- ODBC driver: `SQLite3 ODBC Driver` (64-bit)

Power BI Desktop supports ODBC under **Get Data > More > Other > ODBC**. Microsoft also documents `Odbc.DataSource` / `Odbc.Query` for Power Query M, and DSN connection strings such as `dsn=Name`.

## Files

- `create_powerbi_odbc_dsn.ps1` recreates the User DSN for this database.
- `queries/InventoryManagement_ODBC_Queries.pq` contains ready-to-use Power Query M queries.
- `dax/InventoryManagement_Measures.dax` contains starter DAX measures for the report.

## Build The New Power BI Report

1. Open **Power BI Desktop**.
2. Choose **Get Data > More > Other > ODBC**.
3. Select DSN `ProductManagementInventory`.
4. Choose **Import** mode for the SQLite database.
5. Load these base tables: `products`, `inventory`, `sales`, `date`.
6. Create relationships:
   - `products[ProductID]` 1-to-many `inventory[ProductID]`
   - `products[ProductID]` 1-to-many `sales[ProductID]`
   - `date[Date]` 1-to-many `sales[Date]`
7. Add the measures from `dax/InventoryManagement_Measures.dax`.
8. Build report pages for Overview, Inventory Status, Sales Performance, and Low Stock.

## Optional Advanced Editor Route

Instead of using the Navigator, create blank queries and paste the definitions from `queries/InventoryManagement_ODBC_Queries.pq`. Those queries use `Odbc.Query("dsn=ProductManagementInventory", "...")` so the report stays tied to the SQLite ODBC DSN.

## Existing PBIX Template

I also prepared a copy of your existing Power BI file as the ODBC report template:

`template/Inventory_Control_Management_ODBC_Template.pbix`

Open that file in Power BI Desktop, save it as `Inventory_Control_Management_ODBC.pbix`, then rebind/load the tables through DSN `ProductManagementInventory`. Full instructions are in:

`template/USE_EXISTING_PBIX_AS_ODBC_TEMPLATE.md`

