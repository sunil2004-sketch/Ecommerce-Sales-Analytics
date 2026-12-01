import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------
# CURRENCY CONVERSION
# ---------------------------------------

USD_TO_INR = 92.30


def format_inr(value):

    value = round(float(value), 2)

    sign = "-" if value < 0 else ""

    integer_part, decimal_part = f"{abs(value):.2f}".split(".")

    # Indian number formatting
    if len(integer_part) > 3:

        last_three = integer_part[-3:]
        remaining = integer_part[:-3]

        groups = []

        while remaining:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]

        integer_part = ",".join(groups + [last_three])

    return f"{sign}₹{integer_part}.{decimal_part}"


def currency_axis(value, position):

    return f"₹{value:,.0f}"


# ---------------------------------------
# DASHBOARD TITLE
# ---------------------------------------

st.title("📊 E-Commerce Sales Analytics Dashboard")

st.markdown("### Business Performance and Sales Analysis")

st.caption(
    "Currency: Indian Rupees (INR) | "
    "Conversion Rate: 1 USD = ₹92.30"
)

st.divider()

# ---------------------------------------
# LOAD DATASET
# ---------------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(
        "archive (1)/Sample - Superstore.csv",
        encoding="latin1"
    )

    # Convert date columns
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    # Extract year and month
    df["Year"] = df["Order Date"].dt.year

    df["Month"] = df["Order Date"].dt.month

    df["Month Period"] = (
        df["Order Date"].dt.to_period("M").astype(str)
    )

    # Calculate shipping duration
    df["Shipping Duration"] = (
        df["Ship Date"] - df["Order Date"]
    ).dt.days

    # Convert USD into INR
    df["Sales_INR"] = df["Sales"] * USD_TO_INR

    df["Profit_INR"] = df["Profit"] * USD_TO_INR

    return df


df = load_data()


# ---------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------

st.sidebar.header("🔎 Dashboard Filters")

years = sorted(df["Year"].unique())

regions = sorted(df["Region"].unique())

categories = sorted(df["Category"].unique())

segments = sorted(df["Segment"].unique())


selected_years = st.sidebar.multiselect(
    "Select Year",
    years,
    default=years
)


selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)


selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)


selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    segments,
    default=segments
)


# ---------------------------------------
# FILTER DATA
# ---------------------------------------

filtered_df = df[
    (df["Year"].isin(selected_years)) &
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories)) &
    (df["Segment"].isin(selected_segments))
]


if filtered_df.empty:

    st.warning("No records found for the selected filters.")

    st.stop()


# ---------------------------------------
# KEY PERFORMANCE INDICATORS
# ---------------------------------------

st.subheader("📌 Key Performance Indicators")


total_sales = filtered_df["Sales_INR"].sum()

total_profit = filtered_df["Profit_INR"].sum()

total_orders = filtered_df["Order ID"].nunique()

average_order_value = (
    total_sales / total_orders if total_orders else 0
)


col1, col2, col3, col4 = st.columns(4)


col1.metric(
    "Total Sales",
    format_inr(total_sales)
)


col2.metric(
    "Total Profit",
    format_inr(total_profit)
)


col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)


col4.metric(
    "Average Order Value",
    format_inr(average_order_value)
)


st.divider()


# ---------------------------------------
# SALES BY CATEGORY
# ---------------------------------------

st.subheader("📦 Sales Analysis")

col1, col2 = st.columns(2)


with col1:

    st.markdown("#### Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales_INR"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    category_sales.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Category")

    ax.set_ylabel("Sales (INR)")

    ax.set_title("Sales by Category")

    ax.yaxis.set_major_formatter(
        FuncFormatter(currency_axis)
    )

    plt.xticks(rotation=0)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ---------------------------------------
# PROFIT BY REGION
# ---------------------------------------

with col2:

    st.markdown("#### Profit by Region")

    region_profit = (
        filtered_df.groupby("Region")["Profit_INR"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    region_profit.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Region")

    ax.set_ylabel("Profit (INR)")

    ax.set_title("Profit by Region")

    ax.yaxis.set_major_formatter(
        FuncFormatter(currency_axis)
    )

    plt.xticks(rotation=0)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


st.divider()


# ---------------------------------------
# MONTHLY SALES TREND
# ---------------------------------------

st.subheader("📈 Monthly Sales Trend")


monthly_sales = (
    filtered_df.groupby("Month Period")["Sales_INR"]
    .sum()
    .sort_index()
)


fig, ax = plt.subplots(figsize=(12, 5))


monthly_sales.plot(
    kind="line",
    marker="o",
    ax=ax
)


ax.set_xlabel("Month")

ax.set_ylabel("Sales (INR)")

ax.set_title("Monthly Sales Trend")

ax.yaxis.set_major_formatter(
    FuncFormatter(currency_axis)
)


plt.xticks(rotation=45)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


st.divider()


# ---------------------------------------
# CUSTOMER SEGMENT ANALYSIS
# ---------------------------------------

st.subheader("👥 Customer Segment Analysis")

col1, col2 = st.columns(2)


with col1:

    st.markdown("#### Sales by Customer Segment")

    segment_sales = (
        filtered_df.groupby("Segment")["Sales_INR"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    segment_sales.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Customer Segment")

    ax.set_ylabel("Sales (INR)")

    ax.set_title("Sales by Customer Segment")

    ax.yaxis.set_major_formatter(
        FuncFormatter(currency_axis)
    )

    plt.xticks(rotation=0)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


with col2:

    st.markdown("#### Profit by Customer Segment")

    segment_profit = (
        filtered_df.groupby("Segment")["Profit_INR"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    segment_profit.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Customer Segment")

    ax.set_ylabel("Profit (INR)")

    ax.set_title("Profit by Customer Segment")

    ax.yaxis.set_major_formatter(
        FuncFormatter(currency_axis)
    )

    plt.xticks(rotation=0)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


st.divider()


# ---------------------------------------
# TOP 10 PRODUCTS
# ---------------------------------------

st.subheader("🏆 Top 10 Products")


top_products = (
    filtered_df.groupby("Product Name")["Sales_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)


fig, ax = plt.subplots(figsize=(12, 6))


top_products.sort_values().plot(
    kind="barh",
    ax=ax
)


ax.set_xlabel("Sales (INR)")

ax.set_ylabel("Product Name")

ax.set_title("Top 10 Products by Sales")

ax.xaxis.set_major_formatter(
    FuncFormatter(currency_axis)
)


plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


st.divider()


# ---------------------------------------
# SHIPPING ANALYSIS
# ---------------------------------------

st.subheader("🚚 Shipping Analysis")


shipping_analysis = (
    filtered_df.groupby("Ship Mode")
    .agg(
        Total_Orders=("Order ID", "nunique"),

        Average_Shipping_Days=(
            "Shipping Duration", "mean"
        ),

        Total_Sales_INR=("Sales_INR", "sum")
    )
    .round(2)
)


shipping_analysis = shipping_analysis.rename(
    columns={
        "Total_Orders": "Total Orders",
        "Average_Shipping_Days": "Average Shipping Days",
        "Total_Sales_INR": "Total Sales (INR)"
    }
)


shipping_analysis["Total Sales (INR)"] = (
    shipping_analysis["Total Sales (INR)"].apply(format_inr)
)


st.dataframe(
    shipping_analysis,
    use_container_width=True
)


st.divider()


# ---------------------------------------
# FILTERED DATA TABLE
# ---------------------------------------

st.subheader("📋 Filtered Sales Data")


display_columns = [
    "Order ID",
    "Order Date",
    "Customer Name",
    "Region",
    "Category",
    "Product Name",
    "Sales",
    "Sales_INR",
    "Profit",
    "Profit_INR"
]


display_df = filtered_df[display_columns].copy()


display_df = display_df.rename(
    columns={
        "Sales": "Original Sales (USD)",
        "Sales_INR": "Sales (INR)",
        "Profit": "Original Profit (USD)",
        "Profit_INR": "Profit (INR)"
    }
)


st.dataframe(
    display_df,
    use_container_width=True
)


# ---------------------------------------
# FOOTER
# ---------------------------------------

st.divider()

st.success("Dashboard Loaded Successfully!")


st.caption(
    "E-Commerce Sales Analytics Project | "
    "Developed using Python, Pandas, Matplotlib and Streamlit"
)

st.caption(
    "All dashboard monetary values are converted from USD to INR "
    "using the fixed project exchange rate of ₹92.30 per USD."
)