import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# E-COMMERCE SALES ANALYTICS PROJECT
# ==========================================

print("=" * 50)
print("       E-COMMERCE SALES ANALYTICS")
print("=" * 50)


# ==========================================
# 1. DATA LOADING
# ==========================================

df = pd.read_csv(
    "archive (1)/Sample - Superstore.csv",
    encoding="latin1"
)

print("\nDataset Loaded Successfully!")


# ==========================================
# 2. DATA UNDERSTANDING
# ==========================================

print("\n========== DATA UNDERSTANDING ==========")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())


# ==========================================
# 3. DATA CLEANING AND PREPROCESSING
# ==========================================

print("\n========== DATA PREPROCESSING ==========")

# Convert date columns into datetime format

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Extract year and month

df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

# Calculate shipping duration

df['Shipping Duration'] = (
    df['Ship Date'] - df['Order Date']
).dt.days

print("\nData Preprocessing Completed!")

print("\nUpdated Data Types:")
print(df.dtypes)

print("\nShipping Duration Statistics:")
print(df['Shipping Duration'].describe())

print("\nNegative Shipping Durations:")
print((df['Shipping Duration'] < 0).sum())


# ==========================================
# 4. OVERALL BUSINESS PERFORMANCE
# ==========================================

print("\n========== OVERALL BUSINESS PERFORMANCE ==========")

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()
total_quantity = df['Quantity'].sum()

average_order_value = total_sales / total_orders
average_shipping_days = df['Shipping Duration'].mean()

print(f"\nTotal Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Total Quantity Sold: {total_quantity}")
print(f"Average Order Value: ${average_order_value:,.2f}")
print(f"Average Shipping Duration: {average_shipping_days:.2f} days")


# ==========================================
# 5. SALES ANALYSIS BY CATEGORY
# ==========================================

print("\n========== SALES ANALYSIS BY CATEGORY ==========")

category_analysis = df.groupby('Category')[['Sales', 'Profit']].sum()

print("\nCategory-wise Sales and Profit:")
print(category_analysis)

highest_sales_category = category_analysis['Sales'].idxmax()
highest_profit_category = category_analysis['Profit'].idxmax()

print("\nHighest Sales Category:", highest_sales_category)
print("Highest Profit Category:", highest_profit_category)


# ==========================================
# 6. SALES ANALYSIS BY REGION
# ==========================================

print("\n========== SALES ANALYSIS BY REGION ==========")

region_analysis = df.groupby('Region')[['Sales', 'Profit']].sum()

print("\nRegion-wise Sales and Profit:")
print(region_analysis)

highest_sales_region = region_analysis['Sales'].idxmax()
highest_profit_region = region_analysis['Profit'].idxmax()

print("\nHighest Sales Region:", highest_sales_region)
print("Highest Profit Region:", highest_profit_region)


# ==========================================
# 7. SALES ANALYSIS BY CUSTOMER SEGMENT
# ==========================================

print("\n========== CUSTOMER SEGMENT ANALYSIS ==========")

segment_analysis = df.groupby('Segment')[['Sales', 'Profit']].sum()

print("\nSegment-wise Sales and Profit:")
print(segment_analysis)

highest_sales_segment = segment_analysis['Sales'].idxmax()
highest_profit_segment = segment_analysis['Profit'].idxmax()

print("\nHighest Sales Segment:", highest_sales_segment)
print("Highest Profit Segment:", highest_profit_segment)


# ==========================================
# 8. MONTHLY AND YEARLY SALES ANALYSIS
# ==========================================

print("\n========== MONTHLY AND YEARLY SALES ANALYSIS ==========")

# Monthly sales

monthly_sales = df.groupby(
    df['Order Date'].dt.to_period('M')
)['Sales'].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Yearly sales

yearly_sales = df.groupby('Year')['Sales'].sum()

print("\nYearly Sales:")
print(yearly_sales)

best_month = monthly_sales.idxmax()
best_year = yearly_sales.idxmax()

print("\nHighest Sales Month:", best_month)
print("Highest Sales Year:", best_year)


# ==========================================
# 9. TOP 10 PRODUCTS ANALYSIS
# ==========================================

print("\n========== TOP 10 PRODUCTS ANALYSIS ==========")

# Top 10 products based on sales

top_products_sales = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Sales:")
print(top_products_sales)

# Top 10 products based on profit

top_products_profit = (
    df.groupby('Product Name')['Profit']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Profit:")
print(top_products_profit)


# ==========================================
# 10. SHIPPING ANALYSIS
# ==========================================

print("\n========== SHIPPING ANALYSIS ==========")

shipping_analysis = df.groupby('Ship Mode').agg(
    Total_Orders=('Order ID', 'nunique'),
    Average_Shipping_Days=('Shipping Duration', 'mean'),
    Total_Sales=('Sales', 'sum')
)

print("\nShipping Mode Analysis:")
print(shipping_analysis)

fastest_shipping_mode = shipping_analysis[
    'Average_Shipping_Days'
].idxmin()

print("\nFastest Shipping Mode:", fastest_shipping_mode)


# ==========================================
# 11. DATA VISUALIZATION
# ==========================================

print("\n========== CREATING VISUALIZATIONS ==========")


# Chart 1: Sales by Category

plt.figure(figsize=(8, 5))

category_analysis['Sales'].plot(
    kind='bar',
    title='Sales by Category'
)

plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()


# Chart 2: Profit by Region

plt.figure(figsize=(8, 5))

region_analysis['Profit'].plot(
    kind='bar',
    title='Profit by Region'
)

plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()


# Chart 3: Monthly Sales Trend

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker='o'
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.tight_layout()


# Chart 4: Sales by Customer Segment

plt.figure(figsize=(7, 7))

segment_analysis['Sales'].plot(
    kind='pie',
    autopct='%1.1f%%',
    startangle=90
)

plt.title("Sales Distribution by Customer Segment")
plt.ylabel("")
plt.tight_layout()


# Chart 5: Top 10 Products by Sales

plt.figure(figsize=(10, 6))

top_products_sales.sort_values().plot(
    kind='barh',
    title='Top 10 Products by Sales'
)

plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.tight_layout()


# Chart 6: Sales vs Profit

plt.figure(figsize=(8, 5))

plt.scatter(
    df['Sales'],
    df['Profit'],
    alpha=0.5
)

plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()


print("\nAll Visualizations Created Successfully!")

plt.show()


# ==========================================
# 12. BUSINESS INSIGHTS
# ==========================================

print("\n========== BUSINESS INSIGHTS ==========")

print("\n1. Overall Performance:")
print(f"The business generated ${total_sales:,.2f} in sales.")
print(f"The total profit was ${total_profit:,.2f}.")

print("\n2. Category Performance:")
print(f"{highest_sales_category} generated the highest sales.")

print("\n3. Regional Performance:")
print(f"{highest_sales_region} generated the highest sales.")

print("\n4. Customer Segment Performance:")
print(f"{highest_sales_segment} contributed the highest sales.")

print("\n5. Product Performance:")
print(
    f"The highest-selling product was "
    f"{top_products_sales.index[0]}."
)

print("\n6. Shipping Performance:")
print(f"{fastest_shipping_mode} was the fastest shipping mode.")

print("\n7. Monthly Performance:")
print(f"The highest sales month was {best_month}.")


# ==========================================
# PROJECT COMPLETED
# ==========================================

print("\n" + "=" * 50)
print("   E-COMMERCE SALES ANALYTICS COMPLETED")
print("=" * 50)