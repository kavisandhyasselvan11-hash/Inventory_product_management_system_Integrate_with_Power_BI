# Product Management System

A complete **Streamlit + SQLite** application for managing product inventory with full CRUD operations.

## Features

✅ **Add Products** — Create new products with validation
✅ **View Products** — Browse all products in an interactive table
✅ **Update Products** — Modify product details with pre-populated forms
✅ **Delete Products** — Remove products with confirmation
✅ **Data Validation** — Required fields, unique ProductIDs, numeric prices
✅ **Error Handling** — User-friendly error messages
✅ **Power BI Ready** — SQLite database connects directly to Power BI for reporting

## Project Structure

```
product_management_system/
├── app.py              # Main Streamlit application (all code)
├── products.db         # SQLite database (auto-created)
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### 3. Start Using

- **Add Tab**: Create new products
- **View Tab**: Browse all products
- **Update Tab**: Modify existing products
- **Delete Tab**: Remove products

## Database Schema

**Table: `products`**

| Column | Type | Description |
|--------|------|-------------|
| ProductID | TEXT | Unique product identifier (Primary Key) |
| ProductName | TEXT | Product name (required) |
| Category | TEXT | Product category (required) |
| Price | REAL | Price in USD (non-negative) |
| CreatedAt | TIMESTAMP | Auto-set creation time |
| UpdatedAt | TIMESTAMP | Auto-set update time |

## Power BI Integration

### Connect Power BI to SQLite

1. Open **Power BI Desktop**
2. Click **Get Data** → **More** → Search **SQLite**
3. Select **SQLite database**
4. Navigate to: `C:\Users\{username}\product_management_system\products.db`
5. Select the `products` table and load
6. Create visualizations and reports
7. **Refresh** to see latest data from Streamlit

### Benefits

- **Read-only dashboards** — Power BI can't modify data
- **Real-time reporting** — Reflects all Streamlit changes
- **No middleware** — Direct SQLite connection
- **Easy to refresh** — Click refresh in Power BI anytime

## Validation Rules

| Field | Rule |
|-------|------|
| ProductID | Required, must be unique |
| ProductName | Required, non-empty |
| Category | Required, non-empty |
| Price | Must be numeric, non-negative |

## Error Handling

All database operations include:
- ✓ Try-except error catching
- ✓ User-friendly error messages
- ✓ Transaction rollback on failure
- ✓ Connection cleanup

## Testing Checklist

- [ ] Add a product → verify in View tab
- [ ] Add duplicate ProductID → should show error
- [ ] Leave required fields blank → should show error
- [ ] Enter non-numeric price → should show error
- [ ] Update a product → verify changes
- [ ] Delete a product → verify removal
- [ ] Connect Power BI → test data refresh

## Files Generated

- **products.db** — SQLite database (auto-created on first run)
- Size grows with data, fully portable for backup/Power BI

## Troubleshooting

**Q: Database not found?**
A: Run the app once to auto-create `products.db`

**Q: Port 8501 already in use?**
A: Run `streamlit run app.py --server.port 8502`

**Q: Power BI can't connect?**
A: Ensure app.py path in Power BI matches your actual folder location

## Architecture Highlights

- **Single-file design** — All code in `app.py`
- **SQLite backend** — No external database needed
- **Flat structure** — No complex multi-file setup
- **Validation layer** — All input checks before DB write
- **Error resilience** — Graceful failure handling
- **Power BI ready** — Designed for seamless BI integration

---

**Built with**: Streamlit + SQLite + Pandas




# ============================================================================
# POWER BI INTEGRATION DOCUMENTATION (Phase 5)
# ============================================================================

st.divider()
with st.expander("📊 Power BI Integration Guide", expanded=False):
    st.markdown("""
    ### Connecting Power BI to SQLite Database
    
    The product database is stored in **`products.db`** in the project folder. Power BI can connect directly 
    to this SQLite database for reporting and analytics.
    
    #### Steps to Connect Power BI:
    
    1. **Open Power BI Desktop**
       - Launch Power BI Desktop on your computer
    
    2. **Get Data → More...**
       - Click on "Get Data" button
       - Select "More..." to see all available sources
    
    3. **Search for SQLite**
       - In the search box, type "SQLite"
       - Select "SQLite database"
    
    4. **Connect to products.db**
       - Click on "Connect"
       - Navigate to: `C:\\Users\\{username}\\product_management_system\\products.db`
       - Select the file and click "Open"
    
    5. **Select Tables**
       - Choose the "products" table
       - Click "Load" to import the data
    
    6. **Create Reports**
       - Design visualizations using the products data
       - Refresh data as needed by clicking "Refresh" in Power BI
    
    #### Database Schema:
    
    **Table: `products`**
    | Column | Type | Description |
    |--------|------|-------------|
    | ProductID | TEXT | Unique product identifier (Primary Key) |
    | ProductName | TEXT | Name of the product |
    | Category | TEXT | Product category |
    | Price | REAL | Product price in USD |
    | CreatedAt | TIMESTAMP | Record creation timestamp |
    | UpdatedAt | TIMESTAMP | Record last update timestamp |
    
    #### Refresh Strategy:
    
    - **Manual Refresh**: Click "Refresh" in Power BI to pull latest data from SQLite
    - **Scheduled Refresh**: Set up Power BI to refresh on a schedule if hosting Power BI Service
    - **Real-time Updates**: Close and reopen the Power BI report to see latest changes
    
    #### Notes:
    
    - The connection is **read-only** for Power BI dashboards
    - All data changes are made through this Streamlit application
    - Power BI will not affect data in the SQLite database
    """)

# ============================================================================
# DATABASE FILE INFORMATION
# ============================================================================

if os.path.exists(DB_FILE):
    file_size = os.path.getsize(DB_FILE) / 1024  # Convert to KB
    st.caption(f"💾 Database file exists at: `{os.path.abspath(DB_FILE)}` ({file_size:.2f} KB)")
