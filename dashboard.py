import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ========== CUSTOM CSS ==========
st.markdown("""
<style>
    .main-header {
        color: #1E88E5;
        font-size: 2.5rem;
        font-weight: 700;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .footer {
        color: #7F8C8D;
        text-align: center;
        padding: 20px;
        border-top: 2px solid #ECF0F1;
        margin-top: 30px;
    }
    .chart-title {
        color: #2C3E50;
        font-weight: 600;
        font-size: 1.2rem;
    }
</style>
""", unsafe_allow_html=True)

# ========== LOAD DATA ==========
@st.cache_data
def load_data():
    conn = sqlite3.connect('sales_data.db')
    df = pd.read_sql_query("SELECT * FROM daily_sales", conn)
    conn.close()
    return df

df = load_data()

# ========== HEADER ==========
st.markdown('<h1 class="main-header">Sales Data Dashboard</h1>', unsafe_allow_html=True)
st.markdown("---")

# ========== RAW DATA ==========
with st.expander("View Raw Data"):
    st.dataframe(df, use_container_width=True)

# ========== KPI CARDS ==========
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Total Sales", f"${df['Amount'].sum():,.2f}")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Total Orders", len(df))
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Average Order Value", f"${df['Amount'].mean():,.2f}")
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    temp = df['Temperature'].iloc[0]
    st.metric("Temperature", f"{temp}°C", delta="New Orleans")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

# ========== CHARTS ==========
col1, col2 = st.columns(2)

with col1:
    st.markdown('<p class="chart-title">Sales by Store Location</p>', unsafe_allow_html=True)
    store_sales = df.groupby('Store_Location')['Amount'].sum().reset_index()
    fig1 = px.bar(
        store_sales, 
        x='Store_Location', 
        y='Amount',
        title="Total Sales by Store",
        color='Store_Location',
        color_discrete_sequence=['#1E88E5', '#FF6B6B', '#00C853', '#FFA726'],
        labels={'Amount': 'Total Sales ($)', 'Store_Location': 'Store'}
    )
    fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.markdown('<p class="chart-title">Sales by Product</p>', unsafe_allow_html=True)
    product_sales = df.groupby('Product')['Amount'].sum().reset_index()
    fig2 = px.bar(
        product_sales, 
        x='Product', 
        y='Amount',
        title="Total Sales by Product",
        color='Product',
        color_discrete_sequence=['#7C4DFF', '#00BCD4', '#FF4081', '#1E88E5', '#FFA726'],
        labels={'Amount': 'Total Sales ($)', 'Product': 'Product'}
    )
    fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig2, use_container_width=True)

# ========== HISTOGRAM ==========
st.markdown('<p class="chart-title">Sales Amount Distribution</p>', unsafe_allow_html=True)
fig3 = px.histogram(
    df, 
    x='Amount', 
    nbins=20,
    title="Distribution of Order Values",
    labels={'Amount': 'Order Value ($)'},
    color_discrete_sequence=['#1E88E5']
)
fig3.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
st.plotly_chart(fig3, use_container_width=True)

# ========== WEATHER ANALYSIS ==========
st.markdown("---")
st.markdown('<h2 style="color: #2C3E50;">Weather Impact Analysis</h2>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    fig4 = px.scatter(
    df, 
    x='Temperature', 
    y='Amount',
    title="Temperature vs Sales",
    color='Store_Location',
    color_discrete_sequence=['#1E88E5', '#FF6B6B', '#00C853', '#FFA726'],
    labels={'Temperature': 'Temperature (°C)', 'Amount': 'Sales ($)'}
)
    fig4.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig4, use_container_width=True)

with col2:
    fig5 = px.box(
        df, 
        x='Store_Location', 
        y='Amount',
        title="Sales Distribution by Store",
        color='Store_Location',
        color_discrete_sequence=['#1E88E5', '#FF6B6B', '#00C853', '#FFA726'],
        labels={'Amount': 'Sales ($)', 'Store_Location': 'Store'}
    )
    fig5.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig5, use_container_width=True)

# ========== FOOTER ==========
st.markdown("""
<div class="footer">
    <b>Dashboard built with Streamlit</b><br>
    Data source: ETL Pipeline with Weather API Integration
</div>
""", unsafe_allow_html=True)
