import pandas as pd
import matplotlib.pyplot as plt  
# load data

customers = pd.read_csv(r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\customers.csv")
products = pd.read_csv(r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\products.csv")
orders = pd.read_csv(r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\orders.csv")
order_items = pd.read_csv(r"D:\Project\Project\E_Commerce_Sales_Analysis\sql_csv_files\order_items.csv")

# merge all data in one data frame

merged_df = orders.merge(order_items, on = 'o_id').merge(products, on = 'p_id').merge(customers, on = 'c_id')
print(merged_df.columns)

#----------------------------------------------------------------------------------------------------------------
#  DATA CLEANINNG
#----------------------------------------------------------------------------------------------------------------

# check missing values
print(merged_df.isnull().sum())

# check duplicates
print(merged_df.duplicated().sum())

# convert date format 
merged_df['o_date'] = pd.to_datetime(merged_df['o_date'])
merged_df['signup_date'] = pd.to_datetime(merged_df['signup_date'])
print(merged_df['o_date'].dtypes)

#----------------------------------------------------------------------------------------------------------------
#  EXPLORATORY DATA ANALYSIS (EDA)
#----------------------------------------------------------------------------------------------------------------

# create revenue 
merged_df['revenue'] = merged_df['price'] * merged_df['quantity']

# customers who spend the most
print("\nwho customers spend most :")
c_spend_most =  merged_df.groupby('name')['revenue'].sum().sort_values(ascending = False)
print(c_spend_most.head(5))

# repeat customers spend more
print("\nrepeat customers spend more :")
customers_spending = merged_df.groupby('name').agg({
    'o_id' : 'nunique',
    'revenue' : 'sum'})

repeat_customers = customers_spending[customers_spending['o_id'] > 1]
print(repeat_customers.sort_values(by = 'revenue', ascending = False))

# products dominates sales
print("\nproducts dominates sales :")
products_dominates = merged_df.groupby('p_name')['quantity'].sum().reset_index(name='total_quantity').sort_values(by ='total_quantity', ascending=False)
print(products_dominates.head(10))

# monthly sales trends 
print("\nmonthly sales trends : ")
monthly_sales = merged_df.groupby(merged_df['o_date'].dt.month_name())['revenue'].sum().reset_index(name='total_revenue').sort_values(by = 'total_revenue', ascending = False)
print(monthly_sales)

# Revenue distribution by category
print("\nrevenue distribution by category : ")
category_revenue = merged_df.groupby('category')['revenue'].sum().reset_index(name='total_revenue').sort_values (by = 'total_revenue', ascending=False)
print(category_revenue)

#----------------------------------------------------------------------------------------------------------------
#   visualization
#----------------------------------------------------------------------------------------------------------------
# monthly sales
plt.figure(figsize=(10,5))
plt.plot(monthly_sales['o_date'], monthly_sales['total_revenue'])
plt.title("monthly sales")
plt.xlabel("Months")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.show()

# top products
top_10_product = products_dominates.head(10)
plt.figure(figsize=(10,5))
plt.bar(top_10_product['p_name'], top_10_product['total_quantity'], edgecolor = 'black')
plt.title("top product")
plt.xlabel("Product Name")
plt.ylabel("Quantity")
plt.xticks(rotation=45)
plt.show()

# category distributions
plt.figure(figsize=(10,5))
plt.pie(category_revenue['total_revenue'], labels = category_revenue['category'],autopct = '%1.1f%%')
plt.title("Category Distribution")
plt.show()

# top customers 
top_10_customers = c_spend_most.head(10)
plt.figure(figsize = (10,5))
plt.bar(top_10_customers.index, top_10_customers.values, edgecolor = 'black')
plt.title("top customers")
plt.xlabel("Name")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.show()

#----------------------------------------------------------------------------------------------------------------
# EXPORT ANALYSIS OUTPUTS
#----------------------------------------------------------------------------------------------------------------

c_spend_most.head(10).to_csv(
    r'D:\Project\Project\E_Commerce_Sales_Analysis\py_output_csv\c_spend_most.csv',
    index=True
)

repeat_customers.to_csv(
    r'D:\Project\Project\E_Commerce_Sales_Analysis\py_output_csv\repeat_customers.csv',
    index=True
)

products_dominates.to_csv(
    r'D:\Project\Project\E_Commerce_Sales_Analysis\py_output_csv\products_dominates.csv',
    index=False
)

monthly_sales.to_csv(
    r'D:\Project\Project\E_Commerce_Sales_Analysis\py_output_csv\monthly_sales.csv',
    index=False
)

category_revenue.to_csv(
    r'D:\Project\Project\E_Commerce_Sales_Analysis\py_output_csv\category_revenue.csv',
    index=False
)

print("\nAll analysis files exported successfully!")



