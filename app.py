import os
import sqlite3
import hashlib
import secrets
from datetime import datetime

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Inventory Management System",
    page_icon="\U0001F4E6",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DB_FILE = os.path.join(os.path.dirname(__file__), "inventory.db")


def apply_global_styles():
    st.markdown(
        """
        <style>
        :root {
            --accent: #4f46e5;
            --accent-deep: #312e81;
            --accent-soft: rgba(79, 70, 229, 0.18);
            --secondary: #f97316;
            --secondary-soft: rgba(249, 115, 22, 0.20);
            --ink: #172033;
            --muted: #667085;
            --panel: rgba(255, 255, 255, 0.93);
            --line: rgba(49, 46, 129, 0.18);
        }

        .stApp {
            background:
                radial-gradient(circle at 78% 16%, rgba(79, 70, 229, 0.20), transparent 28%),
                linear-gradient(135deg, #e8e7ff 0%, #fff1e7 100%);
            color: var(--ink);
        }

        div[data-testid="stHeader"] {
            background: rgba(238, 237, 255, 0.82);
            backdrop-filter: blur(10px);
        }

        .login-person-icon {
            width: 88px;
            height: 88px;
            margin: 6px auto 0;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #ffffff;
            font-size: 48px;
            line-height: 1;
            background: linear-gradient(135deg, #5b21b6, #0e7490);
            border: 1px solid rgba(49, 46, 129, 0.30);
            box-shadow: 0 14px 30px rgba(49, 46, 129, 0.24);
        }

        .login-title {
            margin: 0 0 14px;
            font-size: 40px;
            font-weight: 800;
            letter-spacing: 0;
            color: var(--ink);
        }

        .login-title-icon {
            margin-right: 12px;
            font-size: 36px;
            vertical-align: -2px;
        }

        div[data-testid="stTextInput"] input {
            background: rgba(238, 237, 255, 0.90);
            border: 1px solid rgba(79, 70, 229, 0.22);
            border-radius: 8px;
        }

        div[data-testid="stHorizontalBlock"] div[data-testid="stMetric"] {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.95), rgba(239, 238, 255, 0.90));
            border: 1px solid rgba(79, 70, 229, 0.20);
            border-radius: 8px;
            padding: 14px 16px;
            box-shadow: 0 10px 24px rgba(31, 41, 55, 0.06);
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid rgba(249, 115, 22, 0.22);
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 10px 24px rgba(31, 41, 55, 0.05);
        }

        button[kind="secondary"] {
            border-radius: 8px;
            border-color: rgba(79, 70, 229, 0.32);
            background: rgba(255, 255, 255, 0.88);
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
            border-bottom: 1px solid var(--line);
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 8px 8px 0 0;
            padding: 10px 14px;
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, var(--accent-soft), var(--secondary-soft));
            color: var(--accent);
        }

        div[data-testid="stAlert"] {
            border-radius: 8px;
            border-color: rgba(255, 138, 101, 0.18);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def category_icon(category):
    icons = {
        "electronics": "💻",
        "clothing": "👕",
        "furniture": "🪑",
        "books": "📚",
        "toys": "🧸",
    }
    return icons.get(str(category).strip().lower(), "📦")


def product_icon(product_name, category=None):
    icons = {
        "laptop": "💻",
        "mouse": "🖱️",
        "keyboard": "⌨️",
        "monitor": "🖥️",
        "t-shirt": "👕",
        "jeans": "👖",
        "jacket": "🧥",
        "shoes": "👟",
        "sofa": "🛋️",
        "table": "🪑",
        "chair": "🪑",
        "bed": "🛏️",
        "novel": "📖",
        "textbook": "📘",
        "comic": "📚",
        "dictionary": "📕",
        "action figure": "🦸",
        "doll": "🧸",
        "puzzle": "🧩",
        "board game": "🎲",
    }
    name = str(product_name).strip().lower()
    return icons.get(name, category_icon(category))


def decorate_product_columns(df):
    if df.empty:
        return df
    display_df = df.copy()
    if "ProductName" in display_df.columns:
        display_df["ProductName"] = display_df.apply(
            lambda row: f"{product_icon(row.get('ProductName'), row.get('Category'))} {row.get('ProductName')}",
            axis=1,
        )
    if "Category" in display_df.columns:
        display_df["Category"] = display_df["Category"].apply(lambda value: f"{category_icon(value)} {value}")
    return display_df


def decorate_category_columns(df):
    if df.empty or "Category" not in df.columns:
        return df
    display_df = df.copy()
    display_df["Category"] = display_df["Category"].apply(lambda value: f"{category_icon(value)} {value}")
    return display_df


def init_session_state():
    defaults = {
        "logged_in": False,
        "user_role": None,
        "username": None,
        "refresh_count": 0,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def create_users_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id TEXT PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT,
            role TEXT DEFAULT 'user',
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            approved_at TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            admin_username TEXT,
            action TEXT,
            details TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS refresh_logs (
            refresh_id INTEGER PRIMARY KEY AUTOINCREMENT,
            refreshed_by TEXT,
            refresh_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            rows_affected INTEGER,
            status TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_requests (
            request_id TEXT PRIMARY KEY,
            user_id TEXT,
            username TEXT,
            product_id INTEGER,
            product_name TEXT,
            quantity_requested INTEGER,
            current_stock INTEGER,
            action_type TEXT,
            reason TEXT,
            status TEXT DEFAULT 'pending',
            approved_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            approved_at TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_updates (
            update_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            product_name TEXT,
            quantity_added INTEGER,
            previous_stock INTEGER,
            new_stock INTEGER,
            user_id TEXT,
            username TEXT,
            request_id TEXT,
            update_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_update_requests (
            request_id TEXT PRIMARY KEY,
            user_id TEXT,
            username TEXT,
            product_id INTEGER,
            current_product_name TEXT,
            requested_product_name TEXT,
            current_category TEXT,
            requested_category TEXT,
            current_unit_price REAL,
            requested_unit_price REAL,
            reason TEXT,
            status TEXT DEFAULT 'pending',
            approved_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            approved_at TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
        )
    """)
    conn.commit()
    conn.close()


def hash_password(password):
    """Hash passwords for storage.

    New passwords use PBKDF2 with a per-password salt. Legacy SHA-256 hashes
    are still accepted by verify_password so existing users can keep logging in.
    """
    salt = secrets.token_hex(16)
    iterations = 260000
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), iterations).hex()
    return f"pbkdf2_sha256${iterations}${salt}${digest}"


def verify_password(stored_hash, password):
    if stored_hash.startswith("pbkdf2_sha256$"):
        try:
            _, iterations, salt, expected = stored_hash.split("$", 3)
            digest = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode(),
                salt.encode(),
                int(iterations),
            ).hex()
            return secrets.compare_digest(digest, expected)
        except ValueError:
            return False

    # Backward compatibility for existing SHA-256-only passwords.
    return secrets.compare_digest(stored_hash, hashlib.sha256(password.encode()).hexdigest())


def create_admin_user():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT 1 FROM users WHERE username = ?", ("admin",))
        if not cursor.fetchone():
            cursor.execute("""
                INSERT INTO users (user_id, username, password, email, role, status, approved_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                "ADMIN_001",
                "admin",
                hash_password("admin123"),
                "admin@inventory.com",
                "admin",
                "approved",
                datetime.now(),
            ))
            conn.commit()
    finally:
        conn.close()


def register_user(username, password, email):
    username = username.strip()
    email = email.strip()
    if not username or not password or not email:
        return False, "Please fill all fields."
    if len(password) < 6:
        return False, "Password must be at least 6 characters."

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        user_id = f"USER_{datetime.now().strftime('%Y%m%d%H%M%S%f')}"
        cursor.execute("""
            INSERT INTO users (user_id, username, password, email, role, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, username, hash_password(password), email, "user", "pending"))
        conn.commit()
        return True, "Registration successful. Awaiting admin approval."
    except sqlite3.IntegrityError:
        return False, "Username already exists."
    except Exception as exc:
        return False, f"Registration error: {exc}"
    finally:
        conn.close()


def authenticate_user(username, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT user_id, username, password, email, role, status
        FROM users
        WHERE username = ?
    """, (username.strip(),))
    user = cursor.fetchone()
    conn.close()

    if not user or not verify_password(user["password"], password):
        return False, "Invalid credentials."
    if user["status"] == "pending":
        return False, "Your account is pending admin approval."
    if user["status"] != "approved":
        return False, "Your account is not active."
    return True, user["role"]


def get_current_user_id():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users WHERE username = ?", (st.session_state.username,))
    row = cursor.fetchone()
    conn.close()
    return row["user_id"] if row else None


def read_df(query, params=None):
    conn = get_db_connection()
    try:
        return pd.read_sql(query, conn, params=params or ())
    except Exception as exc:
        st.error(f"Database query failed: {exc}")
        return pd.DataFrame()
    finally:
        conn.close()


def execute_write(query, params=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, params or ())
        conn.commit()
    finally:
        conn.close()


def get_pending_users():
    return read_df("""
        SELECT user_id, username, email, created_at
        FROM users
        WHERE status = 'pending'
        ORDER BY created_at DESC
    """)


def approve_user(user_id):
    execute_write(
        "UPDATE users SET status = 'approved', approved_at = ? WHERE user_id = ?",
        (datetime.now(), user_id),
    )


def reject_user(user_id):
    execute_write("DELETE FROM users WHERE user_id = ?", (user_id,))


def get_all_users():
    return read_df("""
        SELECT user_id, username, email, role, status, created_at, approved_at,
               CASE
                   WHEN password LIKE 'pbkdf2_sha256$%' THEN 'PBKDF2 encrypted hash'
                   ELSE 'Legacy SHA-256 hash'
               END AS password_storage
        FROM users
        ORDER BY created_at DESC, username
    """)


def reset_user_password(user_id, new_password):
    if len(new_password) < 6:
        return False, "Password must be at least 6 characters."
    execute_write(
        "UPDATE users SET password = ? WHERE user_id = ?",
        (hash_password(new_password), user_id),
    )
    return True, "Password reset successfully."


def delete_user_account(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT username, role FROM users WHERE user_id = ?", (user_id,))
        user = cursor.fetchone()
        if not user:
            return False, "User not found."
        if user["username"] == "admin" or user["role"] == "admin":
            return False, "Admin accounts cannot be deleted from this screen."

        cursor.execute("DELETE FROM users WHERE user_id = ?", (user_id,))
        conn.commit()
        return True, f"Deleted user: {user['username']}."
    except Exception as exc:
        conn.rollback()
        return False, f"Error: {exc}"
    finally:
        conn.close()


def log_admin_action(admin_username, action, details):
    execute_write(
        "INSERT INTO admin_logs (admin_username, action, details) VALUES (?, ?, ?)",
        (admin_username, action, details),
    )


def refresh_database():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        counts = []
        for table in ("products", "inventory", "sales", "product_update_requests"):
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            counts.append(cursor.fetchone()[0])
        total_rows = sum(counts)
        cursor.execute(
            "INSERT INTO refresh_logs (refreshed_by, rows_affected, status) VALUES (?, ?, ?)",
            (st.session_state.username, total_rows, "success"),
        )
        conn.commit()
        return total_rows
    finally:
        conn.close()


def get_dashboard_metrics():
    conn = get_db_connection()
    metrics = {}
    try:
        metrics["total_revenue"] = pd.read_sql("SELECT SUM(Revenue) AS total FROM sales", conn)["total"][0] or 0
        metrics["total_units"] = pd.read_sql("SELECT SUM(QuantitySold) AS total FROM sales", conn)["total"][0] or 0
        metrics["total_stock"] = pd.read_sql("SELECT SUM(StockQuantity) AS total FROM inventory", conn)["total"][0] or 0
        metrics["low_stock"] = pd.read_sql("""
            SELECT COUNT(*) AS count
            FROM inventory
            WHERE StockQuantity < ReorderLevel
        """, conn)["count"][0] or 0
    except Exception as exc:
        st.error(f"Unable to load dashboard metrics: {exc}")
        metrics = {"total_revenue": 0, "total_units": 0, "total_stock": 0, "low_stock": 0}
    finally:
        conn.close()
    return metrics


def get_product_performance():
    return read_df("""
        SELECT p.ProductName, p.Category, SUM(s.QuantitySold) AS TotalUnits, SUM(s.Revenue) AS TotalRevenue
        FROM sales s
        JOIN products p ON s.ProductID = p.ProductID
        GROUP BY s.ProductID, p.ProductName, p.Category
        ORDER BY TotalUnits DESC
        LIMIT 10
    """)


def get_category_sales():
    return read_df("""
        SELECT p.Category, COUNT(DISTINCT s.SalesID) AS Transactions,
               SUM(s.QuantitySold) AS TotalUnits, SUM(s.Revenue) AS TotalRevenue
        FROM sales s
        JOIN products p ON s.ProductID = p.ProductID
        GROUP BY p.Category
        ORDER BY TotalRevenue DESC
    """)


def get_inventory_status():
    return read_df("""
        SELECT p.ProductID, p.ProductName, p.Category, i.StockQuantity, i.ReorderLevel, p.UnitPrice,
               (i.StockQuantity * p.UnitPrice) AS InventoryValue,
               CASE
                   WHEN i.StockQuantity < i.ReorderLevel THEN 'LOW STOCK'
                   WHEN i.StockQuantity < (i.ReorderLevel * 1.5) THEN 'CAUTION'
                   ELSE 'OK'
               END AS Status
        FROM products p
        JOIN inventory i ON p.ProductID = i.ProductID
        ORDER BY InventoryValue DESC
    """)


def get_sales_trend():
    return read_df("""
        SELECT d.MonthName AS Month, COUNT(DISTINCT s.SalesID) AS Transactions,
               SUM(s.QuantitySold) AS TotalUnits, SUM(s.Revenue) AS Revenue
        FROM sales s
        JOIN date d ON s.Date = d.Date
        GROUP BY d.Year, d.Month, d.MonthName
        ORDER BY d.Year DESC, d.Month DESC
    """)


def get_products_for_stock_request():
    return read_df("""
        SELECT p.ProductID, p.ProductName, i.StockQuantity
        FROM products p
        JOIN inventory i ON p.ProductID = i.ProductID
        ORDER BY p.ProductName
    """)


def get_products_for_update_request():
    return read_df("""
        SELECT ProductID, ProductName, Category, UnitPrice
        FROM products
        ORDER BY ProductName
    """)


def request_product_update(
    user_id,
    username,
    product_id,
    current_product_name,
    requested_product_name,
    current_category,
    requested_category,
    current_unit_price,
    requested_unit_price,
    reason,
):
    if not requested_product_name.strip() or not requested_category.strip():
        return False, "Product name and category are required."
    if float(requested_unit_price) < 0:
        return False, "Unit price cannot be negative."

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        request_id = f"PRODUCT_{user_id}_{product_id}_{datetime.now().strftime('%Y%m%d%H%M%S%f')}"
        cursor.execute("""
            INSERT INTO product_update_requests
            (request_id, user_id, username, product_id, current_product_name, requested_product_name,
             current_category, requested_category, current_unit_price, requested_unit_price, reason, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            request_id,
            user_id,
            username,
            int(product_id),
            current_product_name,
            requested_product_name.strip(),
            current_category,
            requested_category.strip(),
            float(current_unit_price),
            float(requested_unit_price),
            reason.strip(),
            "pending",
        ))
        conn.commit()
        return True, "Product update request submitted. Awaiting admin approval."
    except Exception as exc:
        conn.rollback()
        return False, f"Error: {exc}"
    finally:
        conn.close()


def get_pending_product_update_requests():
    return read_df("""
        SELECT request_id, username, product_id, current_product_name, requested_product_name,
               current_category, requested_category, current_unit_price, requested_unit_price,
               reason, created_at
        FROM product_update_requests
        WHERE status = 'pending'
        ORDER BY created_at DESC
    """)


def approve_product_update_request(request_id, admin_username):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT *
            FROM product_update_requests
            WHERE request_id = ? AND status = 'pending'
        """, (request_id,))
        request = cursor.fetchone()
        if not request:
            return False, "Request not found or already handled."

        cursor.execute("""
            UPDATE products
            SET ProductName = ?, Category = ?, UnitPrice = ?
            WHERE ProductID = ?
        """, (
            request["requested_product_name"],
            request["requested_category"],
            float(request["requested_unit_price"]),
            int(request["product_id"]),
        ))
        cursor.execute("""
            UPDATE product_update_requests
            SET status = 'approved', approved_by = ?, approved_at = ?
            WHERE request_id = ?
        """, (admin_username, datetime.now(), request_id))
        conn.commit()
        return True, f"Product updated: {request['requested_product_name']}."
    except Exception as exc:
        conn.rollback()
        return False, f"Error: {exc}"
    finally:
        conn.close()


def reject_product_update_request(request_id, admin_username):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE product_update_requests
            SET status = 'rejected', approved_by = ?, approved_at = ?
            WHERE request_id = ?
        """, (admin_username, datetime.now(), request_id))
        conn.commit()
        return True, "Product update request rejected."
    except Exception as exc:
        conn.rollback()
        return False, f"Error: {exc}"
    finally:
        conn.close()


def request_stock_addition(user_id, username, product_id, product_name, quantity, current_stock, reason):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        request_id = f"STOCK_{user_id}_{product_id}_{datetime.now().strftime('%Y%m%d%H%M%S%f')}"
        cursor.execute("""
            INSERT INTO stock_requests
            (request_id, user_id, username, product_id, product_name, quantity_requested,
             current_stock, action_type, reason, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            request_id,
            user_id,
            username,
            int(product_id),
            product_name,
            int(quantity),
            int(current_stock),
            "allocate",
            reason.strip(),
            "pending",
        ))
        conn.commit()
        return True, "Stock request submitted. Awaiting admin approval."
    except Exception as exc:
        conn.rollback()
        return False, f"Error: {exc}"
    finally:
        conn.close()


def get_pending_stock_requests():
    return read_df("""
        SELECT request_id, username, product_name, quantity_requested, current_stock, reason, created_at
        FROM stock_requests
        WHERE status = 'pending'
        ORDER BY created_at DESC
    """)


def approve_stock_request(request_id, admin_username):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT user_id, username, product_id, product_name, quantity_requested
            FROM stock_requests
            WHERE request_id = ? AND status = 'pending'
        """, (request_id,))
        request = cursor.fetchone()
        if not request:
            return False, "Request not found or already handled."

        cursor.execute("SELECT StockQuantity FROM inventory WHERE ProductID = ?", (request["product_id"],))
        stock_row = cursor.fetchone()
        if not stock_row:
            return False, "Inventory row not found for this product."

        previous_stock = int(stock_row["StockQuantity"])
        quantity = int(request["quantity_requested"])
        if quantity > previous_stock:
            return False, (
                f"Cannot approve. Requested {quantity} units, but only "
                f"{previous_stock} units are available."
            )

        new_stock = previous_stock - quantity

        cursor.execute("UPDATE inventory SET StockQuantity = ? WHERE ProductID = ?", (new_stock, request["product_id"]))
        cursor.execute("""
            INSERT INTO stock_updates
            (product_id, product_name, quantity_added, previous_stock, new_stock, user_id, username, request_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            request["product_id"],
            request["product_name"],
            quantity,
            previous_stock,
            new_stock,
            request["user_id"],
            request["username"],
            request_id,
        ))
        cursor.execute("""
            UPDATE stock_requests
            SET status = 'approved', approved_by = ?, approved_at = ?
            WHERE request_id = ?
        """, (admin_username, datetime.now(), request_id))
        conn.commit()
        return True, f"Stock allocated: {quantity} units of {request['product_name']}."
    except Exception as exc:
        conn.rollback()
        return False, f"Error: {exc}"
    finally:
        conn.close()


def reject_stock_request(request_id, admin_username):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            UPDATE stock_requests
            SET status = 'rejected', approved_by = ?, approved_at = ?
            WHERE request_id = ?
        """, (admin_username, datetime.now(), request_id))
        conn.commit()
        return True, "Stock request rejected."
    except Exception as exc:
        conn.rollback()
        return False, f"Error: {exc}"
    finally:
        conn.close()


def get_skyrocket_stocks(days=30, username=None):
    if username:
        return read_df("""
            SELECT product_name, quantity_added AS quantity_allocated, previous_stock, new_stock, username, update_date
            FROM stock_updates
            WHERE update_date >= datetime('now', ?)
              AND username = ?
            ORDER BY update_date DESC
        """, (f"-{int(days)} days", username))

    return read_df("""
        SELECT product_name, quantity_added AS quantity_allocated, previous_stock, new_stock, username, update_date
        FROM stock_updates
        WHERE update_date >= datetime('now', ?)
        ORDER BY update_date DESC
    """, (f"-{int(days)} days",))


def logout():
    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.username = None
    st.rerun()


def show_metrics():
    metrics = get_dashboard_metrics()
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Revenue", f"${metrics['total_revenue']:,.0f}")
    col2.metric("Units Sold", f"{metrics['total_units']:,.0f}")
    col3.metric("Total Stock", f"{metrics['total_stock']:,.0f}")
    col4.metric("Low Stock Items", metrics["low_stock"])


def show_login_page():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.title("📦 Inventory Management System")
        st.markdown(
            """
            <style>
            div[data-testid="stMarkdownContainer"] h1:not(.login-title) {
                display: none;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )
        icon_col, form_col = st.columns([0.22, 1])
        with icon_col:
            st.markdown('<div class="login-person-icon">&#128100;</div>', unsafe_allow_html=True)
        with form_col:
            st.markdown(
                '<h1 class="login-title"><span class="login-title-icon">&#128230;</span>Inventory Management System</h1>',
                unsafe_allow_html=True,
            )
        login_tab, register_tab = st.tabs(["Login", "Register"])

        with login_tab:
            st.subheader("User Login")
            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")
            if st.button("Login", width="stretch"):
                if username and password:
                    success, result = authenticate_user(username, password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.username = username.strip()
                        st.session_state.user_role = result
                        st.success(f"Welcome {username.strip()}!")
                        st.rerun()
                    else:
                        st.error(result)
                else:
                    st.warning("Please enter both username and password.")
            st.info("Demo admin credentials: admin / admin123")

        with register_tab:
            st.subheader("New User Registration")
            new_username = st.text_input("Choose Username", key="reg_username")
            new_password = st.text_input("Choose Password", type="password", key="reg_password")
            new_email = st.text_input("Email", key="reg_email")
            if st.button("Register", width="stretch"):
                success, message = register_user(new_username, new_password, new_email)
                if success:
                    st.success(message)
                else:
                    st.error(message)


def show_admin_dashboard():
    col1, col2, col3 = st.columns([3, 1, 1])
    col1.title("👤 Admin Dashboard")
    if col2.button("Refresh Data", width="stretch"):
        rows = refresh_database()
        log_admin_action(st.session_state.username, "DATA_REFRESH", f"Refreshed {rows} rows")
        st.success(f"Data refreshed. {rows} rows checked.")
        st.rerun()
    if col3.button("Logout", width="stretch"):
        logout()

    st.divider()
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "Dashboard", "User Management", "Stock Requests", "Product Updates", "Analytics", "Inventory", "Logs"
    ])

    with tab1:
        st.subheader("Real-Time Metrics")
        show_metrics()
        left, right = st.columns(2)
        left.subheader("🏆 Top Products")
        left.dataframe(decorate_product_columns(get_product_performance()), width="stretch", hide_index=True)
        right.subheader("🗂️ Sales by Category")
        right.dataframe(decorate_category_columns(get_category_sales()), width="stretch", hide_index=True)

    with tab2:
        st.subheader("Pending User Approvals")
        pending_users = get_pending_users()
        st.metric("Pending Users", len(pending_users))
        if pending_users.empty:
            st.success("No pending approvals.")
        for _, row in pending_users.iterrows():
            col_a, col_b, col_c, col_d = st.columns([2, 2, 1, 1])
            col_a.write(row["username"])
            col_b.write(row["email"])
            if col_c.button("Approve", key=f"approve_{row['user_id']}"):
                approve_user(row["user_id"])
                log_admin_action(st.session_state.username, "USER_APPROVED", f"Approved user: {row['username']}")
                st.rerun()
            if col_d.button("Reject", key=f"reject_{row['user_id']}"):
                reject_user(row["user_id"])
                log_admin_action(st.session_state.username, "USER_REJECTED", f"Rejected user: {row['username']}")
                st.rerun()

        st.divider()
        st.subheader("Existing User Profiles")
        st.caption("Passwords are never displayed. The table shows how each password is stored, and admins can reset a user's password when needed.")
        users = get_all_users()
        if users.empty:
            st.info("No users found.")
        else:
            st.dataframe(
                users[["username", "email", "role", "status", "password_storage", "created_at", "approved_at"]],
                width="stretch",
                hide_index=True,
            )

            st.subheader("Reset User Password")
            user_options = {
                f"{row.username} ({row.role}, {row.status})": row.user_id
                for row in users.itertuples(index=False)
            }
            selected_user = st.selectbox("Select User", list(user_options.keys()))
            new_password = st.text_input("New Password", type="password", key="admin_reset_password")
            confirm_password = st.text_input("Confirm New Password", type="password", key="admin_confirm_reset_password")
            if st.button("Reset Password", width="stretch"):
                if not new_password or not confirm_password:
                    st.warning("Enter and confirm the new password.")
                elif new_password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    success, message = reset_user_password(user_options[selected_user], new_password)
                    if success:
                        log_admin_action(st.session_state.username, "PASSWORD_RESET", f"Reset password for {selected_user}")
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)

            st.divider()
            st.subheader("Delete User Account")
            deletable_users = users[(users["username"] != "admin") & (users["role"] != "admin")]
            if deletable_users.empty:
                st.info("No non-admin users are available to delete.")
            else:
                delete_options = {
                    f"{row.username} ({row.role}, {row.status})": row.user_id
                    for row in deletable_users.itertuples(index=False)
                }
                selected_delete_user = st.selectbox("Select User to Delete", list(delete_options.keys()))
                confirm_delete = st.text_input(
                    "Type DELETE to confirm",
                    key="admin_delete_user_confirm",
                    help="Deleting a user removes the login account. Existing request/audit history remains for reporting."
                )
                if st.button("Delete Selected User", width="stretch"):
                    if confirm_delete != "DELETE":
                        st.warning("Type DELETE exactly to confirm this action.")
                    else:
                        success, message = delete_user_account(delete_options[selected_delete_user])
                        if success:
                            log_admin_action(st.session_state.username, "USER_DELETED", message)
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)

    with tab3:
        st.subheader("Pending Stock Requests")
        requests = get_pending_stock_requests()
        st.metric("Stock Requests", len(requests))
        if requests.empty:
            st.success("No pending stock requests.")
        for _, row in requests.iterrows():
            with st.container(border=True):
                col_a, col_b, col_c, col_d, col_e = st.columns([2, 2, 1.5, 1, 1])
                col_a.write(f"User: {row['username']}")
                col_b.write(f"Product: {row['product_name']}")
                col_c.write(f"{row['current_stock']} - {row['quantity_requested']}")
                if col_d.button("Approve", key=f"approve_stock_{row['request_id']}"):
                    success, message = approve_stock_request(row["request_id"], st.session_state.username)
                    if success:
                        log_admin_action(st.session_state.username, "STOCK_APPROVED", message)
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
                if col_e.button("Reject", key=f"reject_stock_{row['request_id']}"):
                    success, message = reject_stock_request(row["request_id"], st.session_state.username)
                    if success:
                        log_admin_action(st.session_state.username, "STOCK_REJECTED", f"Rejected: {row['product_name']}")
                        st.warning(message)
                        st.rerun()
                    else:
                        st.error(message)
                st.caption(f"Reason: {row['reason']}")

    with tab4:
        st.subheader("Pending Product Detail Updates")
        product_requests = get_pending_product_update_requests()
        st.metric("Product Update Requests", len(product_requests))
        if product_requests.empty:
            st.success("No pending product update requests.")
        for _, row in product_requests.iterrows():
            with st.container(border=True):
                st.write(f"Product ID: {row['product_id']} | Requested by: {row['username']}")
                col_a, col_b, col_c = st.columns(3)
                col_a.write(f"Name: {row['current_product_name']} -> {row['requested_product_name']}")
                col_b.write(f"Category: {row['current_category']} -> {row['requested_category']}")
                col_c.write(f"Unit Price: ${row['current_unit_price']:,.2f} -> ${row['requested_unit_price']:,.2f}")
                st.caption(f"Reason: {row['reason']}")
                approve_col, reject_col = st.columns(2)
                if approve_col.button("Approve Product Update", key=f"approve_product_{row['request_id']}"):
                    success, message = approve_product_update_request(row["request_id"], st.session_state.username)
                    if success:
                        log_admin_action(st.session_state.username, "PRODUCT_UPDATE_APPROVED", message)
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
                if reject_col.button("Reject Product Update", key=f"reject_product_{row['request_id']}"):
                    success, message = reject_product_update_request(row["request_id"], st.session_state.username)
                    if success:
                        log_admin_action(st.session_state.username, "PRODUCT_UPDATE_REJECTED", f"Rejected product update for {row['requested_product_name']}")
                        st.warning(message)
                        st.rerun()
                    else:
                        st.error(message)

    with tab5:
        left, right = st.columns(2)
        trend = get_sales_trend()
        left.subheader("Sales Trend")
        left.dataframe(trend, width="stretch", hide_index=True)
        if not trend.empty:
            left.line_chart(trend.set_index("Month")["Revenue"])
        category_sales = get_category_sales()
        right.subheader("Revenue by Category")
        if not category_sales.empty:
            right.bar_chart(category_sales.set_index("Category")["TotalRevenue"])

    with tab6:
        st.subheader("Complete Inventory Status")
        show_all = st.checkbox("Show all products", value=True)
        inventory = get_inventory_status()
        if not show_all and not inventory.empty:
            inventory = inventory[inventory["Status"] != "OK"]
        st.dataframe(decorate_product_columns(inventory), width="stretch", hide_index=True)

    with tab7:
        conn = get_db_connection()
        left, right = st.columns(2)
        try:
            left.subheader("Refresh History")
            left.dataframe(pd.read_sql("SELECT * FROM refresh_logs ORDER BY refresh_id DESC LIMIT 20", conn), width="stretch", hide_index=True)
            right.subheader("Admin Actions")
            right.dataframe(pd.read_sql("SELECT * FROM admin_logs ORDER BY log_id DESC LIMIT 20", conn), width="stretch", hide_index=True)
        finally:
            conn.close()


def show_user_dashboard():
    col1, col2, col3 = st.columns([3, 1, 1])
    col1.title("👤 Dashboard")
    col2.write(f"Welcome, {st.session_state.username}!")
    if col3.button("Logout", width="stretch"):
        logout()

    st.divider()
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Overview", "Reports", "Stock Requests", "Product Updates", "Recently Allocated", "Inventory"])

    with tab1:
        st.subheader("Business Metrics")
        show_metrics()

    with tab2:
        left, right = st.columns(2)
        left.subheader("🏆 Top Products")
        left.dataframe(decorate_product_columns(get_product_performance()), width="stretch", hide_index=True)
        right.subheader("🗂️ Sales by Category")
        right.dataframe(decorate_category_columns(get_category_sales()), width="stretch", hide_index=True)

    with tab3:
        st.subheader("Request Stock Allocation")
        user_id = get_current_user_id()
        products_df = get_products_for_stock_request()
        if products_df.empty:
            st.warning("No products available.")
        else:
            product_options = {
                f"{row.ProductName} ({row.ProductID})": row
                for row in products_df.itertuples(index=False)
            }
            selected_label = st.selectbox("Select Product", list(product_options.keys()))
            selected = product_options[selected_label]
            col_a, col_b = st.columns(2)
            col_a.metric("Current Stock", int(selected.StockQuantity))
            quantity = col_b.number_input("Quantity Requested", min_value=1, value=10, step=1)
            reason = st.text_area("Reason for Request", placeholder="Why do you need this stock?", height=100)
            if st.button("Submit Stock Request", width="stretch"):
                if not reason.strip():
                    st.warning("Please provide a reason for your request.")
                else:
                    success, message = request_stock_addition(
                        user_id,
                        st.session_state.username,
                        selected.ProductID,
                        selected.ProductName,
                        quantity,
                        selected.StockQuantity,
                        reason,
                    )
                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)

        st.subheader("Your Stock Requests")
        user_requests = read_df("""
            SELECT request_id, product_name, quantity_requested, status, created_at, approved_at
            FROM stock_requests
            WHERE username = ?
            ORDER BY created_at DESC
        """, (st.session_state.username,))
        st.dataframe(decorate_product_columns(user_requests.rename(columns={"product_name": "ProductName"})), width="stretch", hide_index=True)

    with tab4:
        st.subheader("Request Product Detail Update")
        user_id = get_current_user_id()
        products_df = get_products_for_update_request()
        if products_df.empty:
            st.warning("No products available.")
        else:
            product_options = {
                f"{row.ProductName} ({row.ProductID})": row
                for row in products_df.itertuples(index=False)
            }
            selected_label = st.selectbox("Select Product to Update", list(product_options.keys()))
            selected = product_options[selected_label]
            col_a, col_b, col_c = st.columns(3)
            new_name = col_a.text_input("Product Name", value=selected.ProductName)
            new_category = col_b.text_input("Category", value=selected.Category)
            new_price = col_c.number_input(
                "Unit Price",
                min_value=0.0,
                value=float(selected.UnitPrice),
                step=1.0,
                format="%.2f",
            )
            reason = st.text_area("Reason for Product Update", placeholder="What should admin know about this change?", height=100)
            if st.button("Submit Product Update Request", width="stretch"):
                has_change = (
                    new_name.strip() != str(selected.ProductName).strip()
                    or new_category.strip() != str(selected.Category).strip()
                    or float(new_price) != float(selected.UnitPrice)
                )
                if not has_change:
                    st.warning("Change at least one product detail before submitting.")
                elif not reason.strip():
                    st.warning("Please provide a reason for your request.")
                else:
                    success, message = request_product_update(
                        user_id,
                        st.session_state.username,
                        selected.ProductID,
                        selected.ProductName,
                        new_name,
                        selected.Category,
                        new_category,
                        selected.UnitPrice,
                        new_price,
                        reason,
                    )
                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)

        st.subheader("Your Product Update Requests")
        product_requests = read_df("""
            SELECT product_id, current_product_name, requested_product_name,
                   current_category, requested_category, current_unit_price,
                   requested_unit_price, status, created_at, approved_at
            FROM product_update_requests
            WHERE username = ?
            ORDER BY created_at DESC
        """, (st.session_state.username,))
        st.dataframe(product_requests, width="stretch", hide_index=True)

    with tab5:
        st.subheader("Your Recently Allocated Stocks")
        skyrocket = get_skyrocket_stocks(days=30, username=st.session_state.username)
        if skyrocket.empty:
            st.info("No stock allocations from your approved requests in the last 30 days.")
        else:
            st.dataframe(decorate_product_columns(skyrocket.rename(columns={"product_name": "ProductName"})), width="stretch", hide_index=True)

    with tab6:
        st.subheader("Inventory Status")
        st.dataframe(decorate_product_columns(get_inventory_status()), width="stretch", hide_index=True)


def main():
    apply_global_styles()
    init_session_state()
    create_users_table()
    create_admin_user()

    if not st.session_state.logged_in:
        show_login_page()
    elif st.session_state.user_role == "admin":
        show_admin_dashboard()
    else:
        show_user_dashboard()


if __name__ == "__main__":
    main()
