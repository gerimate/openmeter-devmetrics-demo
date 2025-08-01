import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
from src.utils.openmeter_client import OpenMeterClient

st.set_page_config(
    page_title="OpenMeter DevMetrics Demo", 
    page_icon="📊", 
    layout="wide"
)

st.title("🚀 Developer Productivity Metrics & AI Cost Attribution")
st.markdown("*Real-time metering of development costs with OpenMeter*")

@st.cache_resource
def get_openmeter_client():
    return OpenMeterClient()

client = get_openmeter_client()

st.sidebar.header("Demo Controls")
team_filter = st.sidebar.selectbox("Select Team", ["All Teams", "Frontend", "Backend", "DevOps"])
date_range = st.sidebar.date_input("Date Range", [datetime.now() - timedelta(days=30), datetime.now()])

st.sidebar.header("Send Test Event")
if st.sidebar.button("Send AI Usage Event:"):
    client.send_ai_usage_event("demo_user", "gpt-4", 1200, 0.036)
    st.sidebar.success("Event sent!")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total AI Cost", "$1,247", "+12%")
with col2:
    st.metric("Avg Cost/Developer", "$89", "-5%")
with col3:
    st.metric("Features Delivered", "23", "+18%")
with col4:
    st.metric("AI ROI", "3.2x", "+0.3x")

st.subheader("📈 AI Usage vs Productivity")
mock_data = pd.DataFrame({
    'Date': pd.date_range('2024-01-01', periods=30),
    'AI_Cost': [50 + i*2 + (i%7)*10 for i in range(30)],
    'Features_Delivered': [2 + (i%5) for i in range(30)]
})

fig = px.line(mock_data, x='Date', y=['AI_Cost', 'Features_Delivered'], 
              title="Daily AI Costs vs Feature Delivery")
st.plotly_chart(fig, use_container_width=True)

st.info("🚧 This is Day 1 of development! More features coming soon...")
