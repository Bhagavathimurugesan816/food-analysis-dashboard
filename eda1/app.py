import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# --- Configuration ---
st.set_page_config(
    page_title="Food Delivery Performance",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Custom Styling (Dark Theme & Cards) ---
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background-color: #0e1117;
        color: #e0e0e0;
    }
    
    /* Card Style */
    .metric-card {
        background-color: #1e2130;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        border: 1px solid #2e3b4e;
    }
    .metric-title {
        color: #a0a0a0;
        font-size: 0.9rem;
        font-weight: 500;
        margin-bottom: 5px;
    }
    .metric-value {
        color: #ffffff;
        font-size: 1.8rem;
        font-weight: 700;
    }
    .metric-delta {
        font-size: 0.8rem;
        font-weight: 400;
    }
    .text-success { color: #00fa9a; }
    .text-danger { color: #ff4b4b; }
    .text-warning { color: #ffd700; }
    
    /* Insight Card Style */
    .insight-card {
        background-color: #161a25;
        border-radius: 8px;
        padding: 15px;
        border-left: 4px solid #4B9CD3;
        margin-bottom: 10px;
    }
    .insight-label {
        color: #8da2bb;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .insight-value {
        color: #ffffff;
        font-size: 1.1rem;
        font-weight: 600;
        margin-top: 5px;
    }

    /* Plotly Chart Background */
    .js-plotly-plot .plotly .main-svg {
        background-color: transparent !important;
    }
    
    /* Hide Streamlit Elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- Data Loading ---
@st.cache_data
def load_data():
    df = pd.read_csv('food_delivery_data.csv')
    df['Order Time'] = pd.to_datetime(df['Order Time'])
    df['Delivery Time'] = pd.to_datetime(df['Delivery Time'])
    df['Order Hour'] = df['Order Time'].dt.hour
    
    # Create Delay Class if not exists
    def classify_delay(duration):
        if duration <= 30: return "On Time"
        elif duration <= 45: return "Minor Delay"
        elif duration <= 60: return "Moderate Delay"
        else: return "Severe Delay"
    
    df['Delay Category'] = df['Delivery Duration'].apply(classify_delay)
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Data file 'food_delivery_data.csv' not found. Please run 'generate_data.py' first.")
    st.stop()

# --- Header ---
col1, col2 = st.columns([1, 6])
with col1:
    st.image("https://cdn-icons-png.flaticon.com/512/732/732200.png", width=60) # Generic Food Icon
with col2:
    st.markdown("# Food Delivery Analysis")
    st.markdown("### Comprehensive Insights & Visualizations")

st.markdown("---")

# --- Key Metrics ---
total_orders = len(df)
avg_duration = df['Delivery Duration'].mean()
on_time_rate = (len(df[df['Delay Category'] == 'On Time']) / total_orders) * 100
severe_delays_rate = (len(df[df['Delay Category'] == 'Severe Delay']) / total_orders) * 100

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">📊 TOTAL ORDERS</div>
        <div class="metric-value">{total_orders:,}</div>
        <div class="metric-delta">Analyzed in dataset</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">⏱️ AVERAGE DURATION</div>
        <div class="metric-value">{avg_duration:.1f} min</div>
        <div class="metric-delta">Across all orders</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">✅ ON-TIME RATE</div>
        <div class="metric-value text-success">{on_time_rate:.1f}%</div>
        <div class="metric-delta">&lt; 30 mins</div>
    </div>
    """, unsafe_allow_html=True)

with m4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">⚠️ SEVERE DELAYS</div>
        <div class="metric-value text-danger">{severe_delays_rate:.1f}%</div>
        <div class="metric-delta">&gt; 60 mins</div>
    </div>
    """, unsafe_allow_html=True)

# --- Key Insights ---
st.markdown("#### 🔍 Key Insights")

# Calculations
restaurant_perf = df.groupby('Restaurant Name')['Delivery Duration'].mean()
slowest_restaurant = restaurant_perf.idxmax()
fastest_restaurant = restaurant_perf.idxmin()

delay_reasons = df[df['Delay Reason'] != 'None']['Delay Reason'].mode()
top_delay_reason = delay_reasons.iloc[0] if not delay_reasons.empty else "N/A"

peak_delay_hour = df.groupby('Order Hour')['Delivery Duration'].mean().idxmax()
peak_delay_hour_fmt = f"{peak_delay_hour:02d}:00"

i1, i2, i3, i4 = st.columns(4)

with i1:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">Most Delayed Restaurant</div>
        <div class="insight-value" style="color: #ff4b4b;">{slowest_restaurant}</div>
    </div>
    """, unsafe_allow_html=True)

with i2:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">Best Performing Restaurant</div>
        <div class="insight-value" style="color: #00fa9a;">{fastest_restaurant}</div>
    </div>
    """, unsafe_allow_html=True)

with i3:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">Top Delay Reason</div>
        <div class="insight-value" style="color: #ffd700;">{top_delay_reason}</div>
    </div>
    """, unsafe_allow_html=True)

with i4:
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-label">Peak Delay Hour</div>
        <div class="insight-value">{peak_delay_hour_fmt}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# --- Visualizations ---

# Row 1: Distribution
st.markdown("#### 📉 Delay Distribution")
fig_dist = px.histogram(
    df, 
    x="Delivery Duration", 
    nbins=40, 
    template="plotly_dark",
    color_discrete_sequence=['#4B9CD3']
)
fig_dist.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=20, r=20, t=20, b=20),
    xaxis_title="Delivery Duration (min)",
    yaxis_title="Number of Orders"
)
st.plotly_chart(fig_dist, use_container_width=True)

st.markdown("---")

# Row 2: Detailed Analysis
c1, c2 = st.columns(2)

with c1:
    st.markdown("#### 📦 Order Volume by Category")
    cat_counts = df['Delay Category'].value_counts().reset_index()
    cat_counts.columns = ['Category', 'Count']
    # Define order
    order = ["On Time", "Minor Delay", "Moderate Delay", "Severe Delay"]
    colors = {"On Time": "#00fa9a", "Minor Delay": "#ffd700", "Moderate Delay": "#ff9f43", "Severe Delay": "#ff4b4b"}
    
    fig_cat = px.bar(
        cat_counts, 
        x='Category', 
        y='Count', 
        color='Category',
        category_orders={'Category': order},
        color_discrete_map=colors,
        template="plotly_dark"
    )
    fig_cat.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", 
        paper_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )
    st.plotly_chart(fig_cat, use_container_width=True)

    st.markdown("#### 🏪 Restaurant Performace (Avg Duration)")
    rest_perf_df = restaurant_perf.sort_values(ascending=True).reset_index()
    fig_rest = px.bar(
        rest_perf_df,
        x='Delivery Duration',
        y='Restaurant Name',
        orientation='h',
        template="plotly_dark",
        color='Delivery Duration',
        color_continuous_scale='RdYlGn_r' # Red is bad (high), Green is good (low)
    )
    fig_rest.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", 
        paper_bgcolor="rgba(0,0,0,0)",
        xaxis_title="Avg Duration (min)"
    )
    st.plotly_chart(fig_rest, use_container_width=True)

with c2:
    st.markdown("#### 🚦 Delay Reasons Distribution")
    reasons_df = df[df['Delay Reason'] != 'None']['Delay Reason'].value_counts().reset_index()
    reasons_df.columns = ['Reason', 'Count']
    
    fig_donut = px.pie(
        reasons_df, 
        values='Count', 
        names='Reason', 
        hole=0.4,
        template="plotly_dark",
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig_donut.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", 
        paper_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig_donut, use_container_width=True)
    
    st.markdown("#### 🕐 Average Delay by Hour of Day")
    hourly_perf = df.groupby('Order Hour')['Delivery Duration'].mean().reset_index()
    fig_line = px.line(
        hourly_perf,
        x='Order Hour',
        y='Delivery Duration',
        markers=True,
        template="plotly_dark",
        color_discrete_sequence=['#ff6b6b']
    )
    fig_line.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", 
        paper_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(tickmode='linear', dtick=1),
        yaxis_title="Avg Duration (min)"
    )
    st.plotly_chart(fig_line, use_container_width=True)

