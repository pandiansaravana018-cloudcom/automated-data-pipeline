import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

REPORT_DIR = BASE_DIR / "reports"

print("Project paths configured!")

product_data = pd.read_csv(
    REPORT_DIR / "product_revenue.csv"
)

customer_data = pd.read_csv(
    REPORT_DIR / "customer_purchases.csv"
)

print("Product Report:")
print(product_data)

print("\nCustomer Report:")
print(customer_data)


# Product-wise Revenue Bar Chart

plt.figure(figsize=(10, 6))

plt.bar(
    product_data["product"],
    product_data["total_revenue"]
)

plt.title("Product-wise Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue (₹)")

plt.tight_layout()

plt.savefig(REPORT_DIR / "product_revenue.png")

plt.show()

print("Product revenue chart generated!")


# Customer-wise Spending Chart

plt.figure(figsize=(10, 6))

plt.bar(
    customer_data["customer"],
    customer_data["total_spent"]
)

plt.title("Customer-wise Spending")
plt.xlabel("Customers")
plt.ylabel("Total Spending (₹)")

plt.tight_layout()

plt.savefig(REPORT_DIR / "customer_spending.png")

plt.show()

print("Customer spending chart generated!")


# Best-selling Products Chart

plt.figure(figsize=(10, 6))

plt.bar(
    product_data["product"],
    product_data["total_quantity"]
)

plt.title("Best-Selling Products")
plt.xlabel("Products")
plt.ylabel("Total Quantity Sold")

plt.tight_layout()

plt.savefig(REPORT_DIR / "best_selling_products.png")

plt.show()

print("Best-selling products chart generated!")


# Sales Summary Dashboard

summary_data = pd.read_csv(
    REPORT_DIR / "sales_summary.csv"
)

total_revenue = summary_data["total_revenue"].iloc[0]
total_orders = summary_data["total_orders"].iloc[0]

total_quantity = product_data["total_quantity"].sum()

fig, ax = plt.subplots(figsize=(9, 5))

ax.axis("off")

ax.text(0.5, 0.8, "SALES SUMMARY DASHBOARD",
        fontsize=18, ha="center", weight="bold")

ax.text(0.5, 0.6, f"Total Revenue: ₹{total_revenue:,.2f}",
        fontsize=15, ha="center")

ax.text(0.5, 0.4, f"Total Orders: {total_orders}",
        fontsize=15, ha="center")

ax.text(0.5, 0.2, f"Total Quantity Sold: {total_quantity}",
        fontsize=15, ha="center")

plt.savefig(REPORT_DIR / "sales_dashboard.png")

plt.show()

print("Sales dashboard generated!")
