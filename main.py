import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import pydeck as pdk
import streamlit.components.v1 as components

# --- 1. Page Configuration ---
st.set_page_config(
    page_title="Enterprise 3D Spatial & BI Analytics Hub",
    page_icon="🌍",
    layout="wide"
)

# Custom High-End Styling
st.markdown("""
    <style>
        .main {background-color: #0b0f19;}
        .stMetric {background-color: #111827; padding: 16px; border-radius: 12px; border: 1px solid #1f2937;}
        h1, h2, h3 {color: #f3f4f6 !important;}
    </style>
""", unsafe_allow_html=True)

# --- 2. Robust Data Generator with Geospatial Coordinates ---
@st.cache_data
def load_or_create_data():
    try:
        df = pd.read_csv('sales_data_geo.csv')
        if 'lat' not in df.columns or 'lon' not in df.columns:
            raise FileNotFoundError
        return df
    except FileNotFoundError:
        np.random.seed(42)
        n = 150
        data = {
            'Region': np.random.choice(['North Hub', 'South Hub', 'East Hub', 'West Hub'], n),
            'Product_Category': np.random.choice(['Cloud SaaS', 'Hardware', 'Enterprise AI', 'Security'], n),
            'Sales': np.random.randint(1500, 15000, n),
            'Profit': np.random.randint(200, 5000, n),
            'Customer_Rating': np.random.uniform(3.2, 5.0, n),
            'lat': np.random.uniform(12.90, 28.60, n), 
            'lon': np.random.uniform(72.80, 88.40, n)  
        }
        df_new = pd.DataFrame(data)
        df_new.to_csv('sales_data_geo.csv', index=False)
        return df_new

df = load_or_create_data()

# --- 3. Advanced Control Panel (Sidebar) ---
st.sidebar.title("🎛️ Control & Intelligence Center")
st.sidebar.markdown("---")

st.sidebar.subheader("📍 Regional Filter")
selected_regions = st.sidebar.multiselect("Select Hubs", df['Region'].unique(), default=list(df['Region'].unique()))

st.sidebar.subheader("💼 Product Line")
selected_categories = st.sidebar.multiselect("Select Verticals", df['Product_Category'].unique(), default=list(df['Product_Category'].unique()))

st.sidebar.markdown("---")
st.sidebar.subheader("🤖 Predictive Simulation")
growth_slider = st.sidebar.slider("Simulate Market Growth (%)", min_value=0, max_value=100, value=15, step=5)

# Filter Data
filtered_df = df[(df['Region'].isin(selected_regions)) & (df['Product_Category'].isin(selected_categories))].copy()

# Apply Simulation math
filtered_df['Simulated_Sales'] = filtered_df['Sales'] * (1 + growth_slider / 100)
filtered_df['Simulated_Profit'] = filtered_df['Profit'] * (1 + (growth_slider / 120))

# --- 4. Main Executive Header ---
st.title("🌍 Enterprise 3D Spatial Intelligence & BI Dashboard")
st.markdown("Merging high-performance 3D geospatial mapping, multi-variable scatter clusters, and embedded corporate BI.")

# --- 5. Executive KPI Metrics Bar ---
col1, col2, col3, col4 = st.columns(4)
total_sales = filtered_df['Simulated_Sales'].sum()
total_profit = filtered_df['Simulated_Profit'].sum()
avg_rating = filtered_df['Customer_Rating'].mean() if not filtered_df.empty else 0
margin = (total_profit / total_sales * 100) if total_sales > 0 else 0

col1.metric("💰 Projected Revenue", f"${total_sales:,.0f}", f"+{growth_slider}% Mode")
col2.metric("📈 Projected Net Profit", f"${total_profit:,.0f}")
col3.metric("⭐ Satisfaction Score", f"{avg_rating:.2f} / 5.0")
col4.metric("📊 Operating Margin", f"{margin:.1f}%")

st.markdown("---")

# --- 6. Core Layout: 3D Geospatial Map vs 3D Scatter Matrix ---
map_col, scatter_col = st.columns(2, gap="medium")

with map_col:
    st.subheader("🗺️ 3D Geospatial Elevation Map")
    st.markdown("Interactive 3D hexagonal/column terrain representation of regional sales volume.")
    
    if not filtered_df.empty:
        view_state = pdk.ViewState(
            latitude=filtered_df['lat'].mean(),
            longitude=filtered_df['lon'].mean(),
            zoom=4.5,
            pitch=50,
            bearing=15
        )
        
        column_layer = pdk.Layer(
            "ColumnLayer",
            data=filtered_df,
            get_position='[lon, lat]',
            get_elevation='Simulated_Sales',
            elevation_scale=15,
            radius=35000,
            get_fill_color='[255, 100, 50, 180]',
            pickable=True,
            auto_highlight=True,
        )
        
        # FIXED: Removed external Mapbox dependency string so map renders a clean dark background natively
        r = pdk.Deck(
            layers=[column_layer],
            initial_view_state=view_state,
            tooltip={"text": "Region: {Region}\nCategory: {Product_Category}\nSales: ${Simulated_Sales:,.0f}"},
            map_style=None  # Built-in default dark/light rendering without needing an external token
        )
        st.pydeck_chart(r)
    else:
        st.warning("No spatial data found for current filters.")

with scatter_col:
    st.subheader("🔬 3D Multi-Variable Cluster Matrix")
    st.markdown("Deep dive vector relationship: **Sales vs Profit vs Rating**.")
    
    if not filtered_df.empty:
        fig = px.scatter_3d(
            filtered_df,
            x='Simulated_Sales',
            y='Simulated_Profit',
            z='Customer_Rating',
            color='Product_Category',
            size='Simulated_Sales',
            opacity=0.85,
            template="plotly_dark"
        )
        fig.update_layout(height=480, margin=dict(l=0, r=0, b=0, t=20))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available.")

st.markdown("---")

# --- 7. Lower Section: Power BI Integration & Detailed Grid ---
pbi_col, data_col = st.columns([1, 1], gap="medium")

with pbi_col:
    st.subheader("📊 Executive Power BI Embedded Hub")
    st.markdown("Official corporate reporting interface via secure iframe wrapper.")
    
    st.markdown("""
        <div style="border: 1px solid #374151; padding: 25px; text-align: center; border-radius: 12px; background-color: #111827; height: 380px; display: flex; flex-direction: column; justify-content: center; align-items: center;">
            <h4 style="color: #60a5fa; margin-bottom: 10px;">Power BI Service Connection Live</h4>
            <p style="color: #9ca3af; font-size: 14px;">Enterprise row-level security and tabular metrics render seamlessly here.</p>
            <code style="background: #030712; padding: 8px 14px; color: #34d399; border-radius: 6px; font-size: 12px; margin-top: 10px;">
                components.iframe("https://app.powerbi.com/view?r=YOUR_KEY", height=350)
            </code>
        </div>
    """, unsafe_allow_html=True)

with data_col:
    st.subheader("📋 Filtered Dataset & Export")
    st.markdown(f"Active records matched: **{len(filtered_df)}** entries.")
    
    csv_bytes = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Processed Simulation CSV",
        data=csv_bytes,
        file_name='enterprise_3d_simulation.csv',
        mime='text/csv',
        use_container_width=True
    )
    
    st.dataframe(filtered_df[['Region', 'Product_Category', 'Simulated_Sales', 'Simulated_Profit', 'Customer_Rating']], height=300, use_container_width=True)