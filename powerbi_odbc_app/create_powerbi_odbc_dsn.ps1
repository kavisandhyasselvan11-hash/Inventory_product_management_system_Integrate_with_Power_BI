$DsnName = "ProductManagementInventory"
$DatabasePath = "C:\Users\sandh\product_management_system\inventory.db"
$DriverName = "SQLite3 ODBC Driver"

$existing = Get-OdbcDsn -Name $DsnName -ErrorAction SilentlyContinue
if ($existing) {
    Remove-OdbcDsn -Name $DsnName -DsnType User -Platform "64-bit"
}

Add-OdbcDsn `
    -Name $DsnName `
    -DriverName $DriverName `
    -DsnType User `
    -Platform "64-bit" `
    -SetPropertyValue @("Database=$DatabasePath", "Description=Product Management SQLite database for Power BI")

Get-OdbcDsn -Name $DsnName | Select-Object Name, DriverName, DsnType, Platform
