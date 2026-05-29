# Power BI Advanced Editor Code For Current Report

Your open report currently has Power Query queries named:

- `inventory`
- `products`
- `sales`

Use **Home > Transform data > Advanced Editor** for each query and paste the matching code below.

## inventory

```powerquery
let
    Source = Odbc.Query(
        "dsn=ProductManagementInventory",
        "SELECT ProductID, StockQuantity, ReorderLevel FROM inventory"
    ),
    #"Changed Type" = Table.TransformColumnTypes(
        Source,
        {
            {"ProductID", Int64.Type},
            {"StockQuantity", Int64.Type},
            {"ReorderLevel", Int64.Type}
        }
    )
in
    #"Changed Type"
```

## products

```powerquery
let
    Source = Odbc.Query(
        "dsn=ProductManagementInventory",
        "SELECT ProductID, ProductName, Category, UnitPrice FROM products"
    ),
    #"Changed Type" = Table.TransformColumnTypes(
        Source,
        {
            {"ProductID", Int64.Type},
            {"ProductName", type text},
            {"Category", type text},
            {"UnitPrice", type number}
        }
    )
in
    #"Changed Type"
```

## sales

```powerquery
let
    Source = Odbc.Query(
        "dsn=ProductManagementInventory",
        "SELECT SalesID, ProductID, Date, QuantitySold, Revenue FROM sales"
    ),
    #"Changed Type" = Table.TransformColumnTypes(
        Source,
        {
            {"SalesID", Int64.Type},
            {"ProductID", Int64.Type},
            {"Date", type date},
            {"QuantitySold", Int64.Type},
            {"Revenue", type number}
        }
    )
in
    #"Changed Type"
```

## Optional DateTable Query

Only add this if you want the `DateTable` to come from SQLite ODBC instead of the existing calculated table.

```powerquery
let
    Source = Odbc.Query(
        "dsn=ProductManagementInventory",
        "SELECT Date, Year, Month, MonthName, Quarter FROM date"
    ),
    #"Changed Type" = Table.TransformColumnTypes(
        Source,
        {
            {"Date", type date},
            {"Year", Int64.Type},
            {"Month", Int64.Type},
            {"MonthName", type text},
            {"Quarter", type text}
        }
    )
in
    #"Changed Type"
```

After pasting all three main queries:

1. Click **Close & Apply**.
2. Click **Refresh**.
3. If visuals are still blank, clear the date slicer.
4. In Model view, confirm relationships:
   - `products[ProductID]` -> `sales[ProductID]`
   - `products[ProductID]` -> `inventory[ProductID]`
   - `DateTable[Date]` -> `sales[Date]`
