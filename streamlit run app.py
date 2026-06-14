import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Shopper Spectrum")
st.subheader("Customer Purchase Behavior Analysis")

# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_csv("online_retail.csv", encoding='latin1')
    return df

df = load_data()

# Dataset Overview
st.header("📊 Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Total Countries", df['Country'].nunique())

with col3:
    st.metric("Total Products", df['StockCode'].nunique())

st.dataframe(df.head())

# Data Cleaning
df = df.dropna()

# Revenue Column
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Sidebar
st.sidebar.header("Filters")

selected_country = st.sidebar.selectbox(
    "Select Country",
    sorted(df['Country'].unique())
)

filtered_df = df[df['Country'] == selected_country]

# Country Analysis
st.header(f"🌍 Analysis for {selected_country}")

st.write("Number of Transactions:", len(filtered_df))

st.write("Total Revenue: ₹", round(filtered_df['Revenue'].sum(), 2))

# Top Products
st.header("🏆 Top 10 Selling Products")

top_products = (
    filtered_df.groupby('Description')['Quantity']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))
top_products.plot(kind='bar', ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

# Revenue by Country
st.header("💰 Top Revenue Generating Countries")

country_revenue = (
    df.groupby('Country')['Revenue']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig2, ax2 = plt.subplots(figsize=(10,5))
country_revenue.plot(kind='bar', ax=ax2)
plt.xticks(rotation=45)
st.pyplot(fig2)

# Monthly Sales Trend
st.header("📈 Monthly Sales Trend")

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

df['Month'] = df['InvoiceDate'].dt.month

monthly_sales = (
    df.groupby('Month')['Revenue']
    .sum()
)

fig3, ax3 = plt.subplots(figsize=(10,5))
monthly_sales.plot(marker='o', ax=ax3)
st.pyplot(fig3)

# Dataset Statistics
st.header("📋 Dataset Statistics")

st.write(df.describe())

# Download Dataset
st.header("⬇ Download Filtered Data")

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="filtered_data.csv",
    mime="text/csv"
)

st.success("Project Dashboard Loaded Successfully!")