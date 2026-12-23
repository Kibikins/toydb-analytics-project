import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

# Set page layout
st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("📊 Interactive Sales Dashboard")

# 1. Create sample data
df = pd.read_csv("/Users/nakiasmith/Documents/toydb-analytics-project/toydb-analytics-project/toystoredata.csv")

# 2. Sidebar filters
st.sidebar.header("Filter Data")
selected_region = st.sidebar.multiselect(
    "Select Region:",
    options=df["Region"].unique(),
    default=df["Region"].unique(),
)

# Filter dataframe based on selection
filtered_df = df[df["Region"].isin(selected_region)]

# 3. Key Metrics (KPIs)
col1, col2 = st.columns(2)
col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,}")
col2.metric("Average Sale", f"${filtered_df['Sales'].mean():.2f}")

# 4. Interactive Plotly Chart
fig = px.bar(
    filtered_df,
    x="Product",
    y="Sales",
    color="Region",
    barmode="group",
    title="Sales by Product and Region",
)
st.plotly_chart(fig, use_container_width=True)

# 5. Raw Data Table
if st.checkbox("Show Raw Data"):
    st.dataframe(filtered_df)