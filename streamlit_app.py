import streamlit as st
import pandas as pd

# PAGE CONFIG 

st.set_page_config(
    page_title="Online Food Delivery Dashboard",
    layout="wide",
    page_icon="🍔"
)

# LOAD DATA

df = pd.read_csv("Online_food_delivery_analysis_cleaned_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# TITLE

st.markdown(
    "<h1 style='text-align:center;color:#1f4e79;'>🍔 ONLINE FOOD DELIVERY BUSINESS INTELLIGENCE DASHBOARD</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

# CLEAN FILTER PANEL

with st.expander("**🔎 Explore Data Filters (Click to Expand)**", expanded=False):

    col1, col2 = st.columns(2)

    with col1:
        city = st.selectbox(
            "Select City",
            ["All"] + sorted(df["City"].dropna().unique().tolist())
        )

        cuisine = st.selectbox(
            "Select Cuisine",
            ["All"] + sorted(df["Cuisine_Type"].dropna().unique().tolist())
        )

    with col2:
        status = st.selectbox(
            "Order Status",
            ["All"] + sorted(df["Order_Status"].dropna().unique().tolist())
        )

        date_range = st.date_input(
            "Select Date Range",
            [df["Order_Date"].min(), df["Order_Date"].max()]
        )

# APPLY FILTER

filtered_df = df.copy()

if city != "All":
    filtered_df = filtered_df[filtered_df["City"] == city]

if cuisine != "All":
    filtered_df = filtered_df[filtered_df["Cuisine_Type"] == cuisine]

if status != "All":
    filtered_df = filtered_df[filtered_df["Order_Status"] == status]

filtered_df = filtered_df[
    filtered_df["Order_Date"].between(
        pd.to_datetime(date_range[0]),
        pd.to_datetime(date_range[1])
    )
]

# KPI CALCULATIONS

total_orders = len(filtered_df)
total_revenue = filtered_df["Final_Amount"].sum()
avg_order_value = filtered_df["Final_Amount"].mean()
avg_delivery_time = filtered_df["Delivery_Time_Min"].mean()
avg_delivery_rating = filtered_df["Delivery_Rating"].mean()

cancelled_orders = filtered_df[filtered_df["Order_Status"] == "Cancelled"].shape[0]
cancellation_rate = (cancelled_orders / total_orders * 100) if total_orders > 0 else 0

profit_margin = filtered_df["Profit_Margin"].mean()
if profit_margin < 1:
    profit_margin *= 100

# KPI DISPLAY

st.subheader("📊 Key Performance Indicators")

col1, col2, col3 = st.columns(3)
col4, col5, col6 = st.columns(3)
col7, col8, col9 = st.columns(3)

col1.metric("📦 Total Orders", f"{total_orders:,}")
col2.metric("💰 Total Revenue", f"₹ {total_revenue:,.2f}")
col3.metric("🛒 Avg Order Value", f"₹ {avg_order_value:.2f}")

col4.metric("🚚 Avg Delivery Time", f"{avg_delivery_time:.1f} mins")
col5.metric("⭐ Avg Delivery Rating", f"{avg_delivery_rating:.1f}")
col6.metric("❌ Cancellation Rate", f"{cancellation_rate:.2f}%")

col7.metric("📊 Profit Margin", f"{profit_margin:.2f}%")

st.markdown("---")

# CHARTS

st.subheader("📊 Business Insights")

col1, col2 = st.columns(2)

with col1:
    st.write("### Payment Mode Distribution")
    st.bar_chart(filtered_df["Payment_Mode"].value_counts())

with col2:
    st.write("### Orders by City")
    st.bar_chart(filtered_df["City"].value_counts())

col1, col2 = st.columns(2)

with col1:
    st.write("### Cuisine Popularity")
    st.bar_chart(filtered_df["Cuisine_Type"].value_counts())

with col2:
    st.write("### Delivery Performance")
    st.bar_chart(filtered_df["Delivery_Performance"].value_counts())

st.markdown("---")

# DATA PREVIEW

st.subheader("📋 Dataset Preview")
st.dataframe(filtered_df.head(50))