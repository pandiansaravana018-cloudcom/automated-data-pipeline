
import sqlite3
import pandas as pd
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "sales.db"
REPORT_DIR = BASE_DIR / "reports"

# 2. Create reports folder if it does not exist
REPORT_DIR.mkdir(exist_ok=True)

# 3. Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

print("Connected to sales database!")

# 4. Total revenue and total orders
summary_query = """
SELECT
    SUM(total_amount) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales;
"""

summary = pd.read_sql_query(summary_query, connection)

summary.to_csv(
    REPORT_DIR / "sales_summary.csv",
    index=False
)

# 5. Product-wise revenue
product_query = """
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;
"""

product_report = pd.read_sql_query(product_query, connection)

product_report.to_csv(
    REPORT_DIR / "product_revenue.csv",
    index=False
)

# 6. Best-selling product
best_selling_query = """
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 1;
"""

best_selling = pd.read_sql_query(
    best_selling_query,
    connection
)

best_selling.to_csv(
    REPORT_DIR / "best_selling_product.csv",
    index=False
)

# 7. Customer-wise purchases
customer_query = """
SELECT
    customer,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_spent
FROM sales
GROUP BY customer
ORDER BY total_spent DESC;
"""

customer_report = pd.read_sql_query(
    customer_query,
    connection
)

customer_report.to_csv(
    REPORT_DIR / "customer_purchases.csv",
    index=False
)

# 8. Close database connection
connection.close()

print("Sales reports generated successfully!")
print("Check your reports folder.")
