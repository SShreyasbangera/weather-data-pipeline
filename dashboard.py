import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="Weather Dashboard", layout="wide")

st.title("🌦 Real-Time Weather Monitoring System")
st.markdown("Interactive multi-city weather dashboard (ETL Pipeline Project)")

# ----------------------------
# LOAD DATA (CSV instead of MySQL)
# ----------------------------
df = pd.read_csv("weather_data.csv")

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# ----------------------------
# LAST UPDATED
# ----------------------------
st.caption(f"Last updated: {df['timestamp'].max()}")

# ----------------------------
# CITY FILTER
# ----------------------------
city = st.selectbox("📍 Select City", sorted(df["city"].unique()))
filtered_df = df[df["city"] == city]

if filtered_df.empty:
    st.warning("No data available")
    st.stop()

# ----------------------------
# LATEST METRICS
# ----------------------------
latest = filtered_df.sort_values("timestamp").iloc[-1]

col1, col2 = st.columns(2)
col1.metric("🌡 Temperature", f"{latest['temperature']} °C")
col2.metric("💧 Humidity", f"{latest['humidity']} %")

# ----------------------------
# CHARTS
# ----------------------------
st.subheader("📈 Weather Trends")

col3, col4 = st.columns(2)

# Temperature Area Chart
fig_temp = px.area(
    filtered_df,
    x="timestamp",
    y="temperature",
    title="Temperature Trend",
    color_discrete_sequence=["#FF5733"]
)
col3.plotly_chart(fig_temp, use_container_width=True)

# Humidity Line Chart
fig_hum = px.line(
    filtered_df,
    x="timestamp",
    y="humidity",
    title="Humidity Trend",
    color_discrete_sequence=["#1f77b4"]
)
col4.plotly_chart(fig_hum, use_container_width=True)

# ----------------------------
# PIE CHART
# ----------------------------
st.subheader("🍩 Humidity Distribution")

fig_pie = px.pie(
    filtered_df,
    names="humidity",
    title="Humidity Distribution"
)
st.plotly_chart(fig_pie, use_container_width=True)

# ----------------------------
# BAR CHART
# ----------------------------
st.subheader("📊 Recent Comparison")

latest_df = filtered_df.tail(5)

fig_bar = px.bar(
    latest_df,
    x="timestamp",
    y=["temperature", "humidity"],
    barmode="group",
    title="Recent Temperature vs Humidity"
)
st.plotly_chart(fig_bar, use_container_width=True)

# ----------------------------
# INSIGHTS
# ----------------------------
st.subheader("📊 Insights")

col5, col6, col7 = st.columns(3)

col5.metric("Avg Temp", f"{round(filtered_df['temperature'].mean(), 2)} °C")
col6.metric("Max Temp", f"{filtered_df['temperature'].max()} °C")
col7.metric("Min Temp", f"{filtered_df['temperature'].min()} °C")

# ----------------------------
# RAW DATA
# ----------------------------
st.subheader("📄 Raw Data")
st.dataframe(filtered_df)