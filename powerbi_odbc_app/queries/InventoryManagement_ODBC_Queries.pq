section InventoryManagement;

shared inventory =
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
    #"Changed Type";

shared products =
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
    #"Changed Type";

shared sales =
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
    #"Changed Type";

shared DateTable =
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
    #"Changed Type";
