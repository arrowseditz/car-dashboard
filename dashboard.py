import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Set page config
st.set_page_config(page_title="Sales Dashboard", layout="wide", initial_sidebar_state="expanded")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('final_cars_dataset.csv')
    return df

df = load_data()

# Title
st.markdown("# 🚗 Car Sales Dashboard FY2024")
st.markdown("---")

# Sidebar filters
st.sidebar.header("Filters")
selected_brands = st.sidebar.multiselect(
    "Select Brands",
    options=df['Brand'].unique(),
    default=df['Brand'].unique()
)

price_range = st.sidebar.slider(
    "Price Range (Lakhs)",
    min_value=float(df['Price_Lakhs'].min()),
    max_value=float(df['Price_Lakhs'].max()),
    value=(float(df['Price_Lakhs'].min()), float(df['Price_Lakhs'].max()))
)

# Filter data
filtered_df = df[
    (df['Brand'].isin(selected_brands)) &
    (df['Price_Lakhs'] >= price_range[0]) &
    (df['Price_Lakhs'] <= price_range[1])
].copy()

filtered_df = filtered_df[filtered_df['Sales_FY2024'].notna()]

# KPI Metrics
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_sales = filtered_df['Sales_FY2024'].sum()
    st.metric("Total Sales", f"₹{total_sales:,.0f}")

with col2:
    avg_price = filtered_df['Price_Lakhs'].mean()
    st.metric("Avg Price", f"₹{avg_price:.2f}L")

with col3:
    avg_rating = filtered_df['Rating'].mean()
    st.metric("Avg Rating", f"{avg_rating:.2f}⭐")

with col4:
    avg_mileage = filtered_df[filtered_df['Mileage_kmpl'].notna()]['Mileage_kmpl'].mean()
    st.metric("Avg Mileage", f"{avg_mileage:.2f} kmpl")

with col5:
    avg_power = filtered_df['Power_BHP'].mean()
    st.metric("Avg Power", f"{avg_power:.2f} BHP")

st.markdown("---")

# Charts
col1, col2 = st.columns(2)

# Sales by Brand
with col1:
    brand_sales = filtered_df.groupby('Brand')['Sales_FY2024'].sum().sort_values(ascending=False)
    fig_brand = px.bar(
        brand_sales,
        x=brand_sales.index,
        y=brand_sales.values,
        title="Total Sales by Brand",
        labels={'x': 'Brand', 'y': 'Sales Count'},
        color=brand_sales.values,
        color_continuous_scale='Viridis'
    )
    fig_brand.update_layout(showlegend=False, xaxis_tickangle=-45)
    st.plotly_chart(fig_brand, use_container_width=True)

# Price vs Sales
with col2:
    fig_scatter = px.scatter(
        filtered_df,
        x='Price_Lakhs',
        y='Sales_FY2024',
        color='Brand',
        size='Rating',
        hover_name='Car_Name',
        title="Price vs Sales Volume",
        labels={'Price_Lakhs': 'Price (Lakhs)', 'Sales_FY2024': 'Sales Count'}
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# Rating Distribution
col1, col2 = st.columns(2)

with col1:
    fig_rating = px.box(
        filtered_df,
        x='Brand',
        y='Rating',
        color='Brand',
        title="Rating Distribution by Brand",
        labels={'Rating': 'Customer Rating'}
    )
    fig_rating.update_layout(showlegend=False, xaxis_tickangle=-45)
    st.plotly_chart(fig_rating, use_container_width=True)

# Mileage Analysis
with col2:
    mileage_df = filtered_df[filtered_df['Mileage_kmpl'].notna()]
    fig_mileage = px.scatter(
        mileage_df,
        x='Mileage_kmpl',
        y='Price_Lakhs',
        color='Brand',
        hover_name='Car_Name',
        title="Mileage vs Price",
        labels={'Mileage_kmpl': 'Mileage (kmpl)', 'Price_Lakhs': 'Price (Lakhs)'}
    )
    st.plotly_chart(fig_mileage, use_container_width=True)

# Top 10 Cars by Sales
st.markdown("---")
st.subheader("🏆 Top 10 Cars by Sales Volume")
top_cars = filtered_df.nlargest(10, 'Sales_FY2024')[['Brand', 'Car_Name', 'Price_Lakhs', 'Rating', 'Sales_FY2024']]
st.dataframe(
    top_cars.style.format({
        'Price_Lakhs': '₹{:.2f}L',
        'Rating': '{:.2f}⭐',
        'Sales_FY2024': '{:,.0f}'
    }),
    use_container_width=True
)

# Power vs Price Analysis
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    fig_power = px.scatter(
        filtered_df,
        x='Power_BHP',
        y='Price_Lakhs',
        color='Brand',
        hover_name='Car_Name',
        title="Power vs Price",
        labels={'Power_BHP': 'Power (BHP)', 'Price_Lakhs': 'Price (Lakhs)'}
    )
    st.plotly_chart(fig_power, use_container_width=True)

with col2:
    # Sales by Price Range
    price_bins = [0, 10, 15, 20, 30]
    filtered_df['Price_Category'] = pd.cut(
        filtered_df['Price_Lakhs'],
        bins=price_bins,
        labels=['0-10L', '10-15L', '15-20L', '20L+']
    )
    price_sales = filtered_df.groupby('Price_Category', observed=True)['Sales_FY2024'].sum()
    fig_price_cat = px.pie(
        values=price_sales.values,
        names=price_sales.index,
        title="Sales Distribution by Price Category",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    st.plotly_chart(fig_price_cat, use_container_width=True)

# Detailed Data Table
st.markdown("---")
st.subheader("📊 Detailed Data View")
display_df = filtered_df[['Brand', 'Car_Name', 'Price_Lakhs', 'Rating', 'Safety_Stars', 'Mileage_kmpl', 'Power_BHP', 'Sales_FY2024']].copy()
display_df = display_df.sort_values('Sales_FY2024', ascending=False)

st.dataframe(
    display_df.style.format({
        'Price_Lakhs': '₹{:.2f}L',
        'Rating': '{:.2f}⭐',
        'Mileage_kmpl': '{:.1f}',
        'Power_BHP': '{:.1f}',
        'Sales_FY2024': '{:,.0f}'
    }),
    use_container_width=True,
    height=400
)

# Summary Stats
st.markdown("---")
st.subheader("📈 Summary Statistics")
col1, col2, col3 = st.columns(3)

with col1:
    st.write("**Brand Analysis**")
    brand_count = filtered_df['Brand'].nunique()
    st.write(f"Total Brands: {brand_count}")
    st.write(f"Total Cars: {len(filtered_df)}")

with col2:
    st.write("**Sales Analysis**")
    st.write(f"Total Sales Units: {filtered_df['Sales_FY2024'].sum():,.0f}")
    st.write(f"Avg Sales per Car: {filtered_df['Sales_FY2024'].mean():,.0f}")

with col3:
    st.write("**Quality Metrics**")
    st.write(f"Avg Safety Stars: {filtered_df['Safety_Stars'].mean():.2f}")
    st.write(f"Max Rating: {filtered_df['Rating'].max():.2f}⭐")
