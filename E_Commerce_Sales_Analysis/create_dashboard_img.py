
import pandas as pd
import matplotlib.pyplot as plt

customers = pd.read_csv(
    r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\customers.csv"
)

products = pd.read_csv(
    r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\products.csv"
)

orders = pd.read_csv(
    r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\orders.csv"
)

order_items = pd.read_csv(
    r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\order_items.csv"
)

merged_df = (
    orders.merge(order_items, on='o_id')
    .merge(products, on='p_id')
    .merge(customers, on='c_id')
)

merged_df['o_date'] = pd.to_datetime(merged_df['o_date'])
merged_df['signup_date'] = pd.to_datetime(merged_df['signup_date'])

# Create revenue column
merged_df['revenue'] = (
    merged_df['price'] * merged_df['quantity']
)

c_spend_most = (
    merged_df.groupby('name')['revenue']
    .sum()
    .sort_values(ascending=False)
)

top_10_customers = c_spend_most.head(10)

products_dominates = (
    merged_df.groupby('p_name')['quantity']
    .sum()
    .reset_index(name='total_quantity')
    .sort_values(by='total_quantity', ascending=False)
)

top_10_product = products_dominates.head(10)

monthly_sales = (
    merged_df.groupby(
        merged_df['o_date'].dt.month_name()
    )['revenue']
    .sum()
    .reset_index(name='total_revenue')
)

# Correct Month Order

month_order = [
    'January', 'February', 'March', 'April',
    'May', 'June', 'July', 'August',
    'September', 'October', 'November', 'December'
]

monthly_sales['o_date'] = pd.Categorical(
    monthly_sales['o_date'],
    categories=month_order,
    ordered=True
)

monthly_sales = monthly_sales.sort_values('o_date')

# ----------------------------------------------------------
# CATEGORY REVENUE
# ----------------------------------------------------------

category_revenue = (
    merged_df.groupby('category')['revenue']
    .sum()
    .reset_index(name='total_revenue')
    .sort_values(by='total_revenue', ascending=False)
)

# ==========================================================
# CREATE DASHBOARD
# ==========================================================

fig, axes = plt.subplots(2, 2, figsize=(18, 10))

# ----------------------------------------------------------
# MAIN TITLE
# ----------------------------------------------------------

fig.suptitle(
    "E-Commerce Sales Analysis Dashboard",
    fontsize=20,
    fontweight='bold',
    y=0.98
)

# ==========================================================
# GRAPH 1 — MONTHLY SALES
# ==========================================================

axes[0, 0].plot(
    monthly_sales['o_date'],
    monthly_sales['total_revenue'],
    marker='o',
    linewidth=2
)

axes[0, 0].set_title(
    "Monthly Revenue Trends",
    fontsize=15,
    fontweight='bold'
)

axes[0, 0].set_xlabel("Months")
axes[0, 0].set_ylabel("Revenue")

axes[0, 0].tick_params(
    axis='x',
    rotation=45
)

axes[0, 0].grid(alpha=0.3)

# ==========================================================
# GRAPH 2 — TOP CUSTOMERS
# ==========================================================

axes[0, 1].bar(
    top_10_customers.index,
    top_10_customers.values,
    edgecolor='black'
)

axes[0, 1].set_title(
    "Top Customers by Revenue",
    fontsize=15,
    fontweight='bold'
)

axes[0, 1].set_xlabel("Customer Name")
axes[0, 1].set_ylabel("Revenue")

axes[0, 1].tick_params(
    axis='x',
    rotation=45
)

axes[0, 1].grid(alpha=0.3)

# ==========================================================
# GRAPH 3 — TOP PRODUCTS
# ==========================================================

axes[1, 0].bar(
    top_10_product['p_name'],
    top_10_product['total_quantity'],
    edgecolor='black'
)

axes[1, 0].set_title(
    "Top Selling Products",
    fontsize=15,
    fontweight='bold'
)

axes[1, 0].set_xlabel("Product Name")
axes[1, 0].set_ylabel("Quantity Sold")

axes[1, 0].tick_params(
    axis='x',
    rotation=45
)

axes[1, 0].grid(alpha=0.3)

# ==========================================================
# GRAPH 4 — CATEGORY DISTRIBUTION
# ==========================================================

axes[1, 1].pie(
    category_revenue['total_revenue'],
    labels=category_revenue['category'],
    autopct='%1.1f%%',
    startangle=140,
    textprops={'fontsize': 8}
)

axes[1, 1].set_title(
    "Revenue Distribution by Category",
    fontsize=15,
    fontweight='bold'
)

# ==========================================================
# ADJUST SPACING
# ==========================================================

plt.subplots_adjust(
    hspace=0.45,
    wspace=0.25,
    bottom=0.12
)

# ==========================================================
# SAVE DASHBOARD
# ==========================================================

plt.savefig(
    "Professional_Ecommerce_Dashboard.png",
    dpi=300,
    bbox_inches='tight'
)

# ==========================================================
# SHOW DASHBOARD
# ==========================================================

plt.show()