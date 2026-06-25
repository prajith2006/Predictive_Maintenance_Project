import streamlit as st
import pandas as pd

# Page Title
st.set_page_config(page_title="Predictive Maintenance Dashboard", layout="wide")

st.title("🔧 Predictive Maintenance and Anomaly Detection")
st.write("6G-Integrated Smart Manufacturing Systems")

# Load Dataset
data = pd.read_csv("data/Thales_Group_Manufacturing.csv")

# Sidebar
st.sidebar.header("Filters")

machine = st.sidebar.selectbox(
    "Select Machine ID",
    sorted(data["Machine_ID"].unique())
)

risk = st.sidebar.slider(
    "Predictive Maintenance Score",
    0.0,
    1.0,
    (0.0, 1.0)
)

mode = st.sidebar.selectbox(
    "Operation Mode",
    data["Operation_Mode"].unique()
)

# Apply Filters
filtered = data[
    (data["Machine_ID"] == machine) &
    (data["Predictive_Maintenance_Score"] >= risk[0]) &
    (data["Predictive_Maintenance_Score"] <= risk[1]) &
    (data["Operation_Mode"] == mode)
]

# KPIs
st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(filtered))
col2.metric("Average Temperature", round(filtered["Temperature_C"].mean(), 2))
col3.metric("Average Error Rate", round(filtered["Error_Rate_%"].mean(), 2))

# Data Table
st.subheader("Filtered Dataset")
st.dataframe(filtered)

# Charts
st.subheader("Charts")

st.bar_chart(filtered["Temperature_C"])

st.line_chart(filtered["Predictive_Maintenance_Score"])

st.bar_chart(filtered["Power_Consumption_kW"])

# Footer
st.success("Dashboard Loaded Successfully!")