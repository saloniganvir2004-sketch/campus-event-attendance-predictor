import joblib
import streamlit as st
import sqlite3
import pandas as pd
from pathlib import Path
import plotly.express as px

st.set_page_config(
    page_title="Campus Event Attendance Predictor",
    layout="wide"
)

DB_PATH = Path("database/database.db")
MODEL_PATH = Path("data/models/best_model.pkl")
model = joblib.load(MODEL_PATH)

conn = sqlite3.connect(DB_PATH)

events = pd.read_sql("""
SELECT
e.event_name,
c.category_name,
e.event_date,
e.day_of_week,
e.start_time,
e.venue_capacity,
w.weather_condition,
a.attendance_count
FROM events e
JOIN categories c
ON e.category_id = c.category_id
JOIN attendance_logs a
ON e.event_id = a.event_id
JOIN weather w
ON a.weather_id = w.weather_id
""", conn)

events["event_date"] = pd.to_datetime(events["event_date"])

st.title("🎓 Campus Event Attendance Predictor")

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #eef6ff 0%, #f8fbff 45%, #e8f0ff 100%);
        background-attachment: fixed;
    }
    .metric-card {
        background: rgba(255,255,255,0.9);
        border-radius: 14px;
        padding: 12px;
        border: 1px solid #d8e6ff;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style='padding:18px;border-radius:16px;background:rgba(255,255,255,0.75);backdrop-filter:blur(8px);border:1px solid #d9e7ff;margin-bottom:18px;'>
        <h3 style='margin:0;color:#1f4e79;'>📊 Campus Event Analytics Dashboard</h3>
        <p style='margin-top:8px;'>Monitor historical events, analyze attendance trends, and predict future attendance using machine learning.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption("📊 AI-powered dashboard for monitoring campus events and predicting attendance")

st.sidebar.header("Filters")

category = st.sidebar.selectbox(
    "Category",
    ["All"] + sorted(events["category_name"].unique().tolist())
)

weather = st.sidebar.selectbox(
    "Weather",
    ["All"] + sorted(events["weather_condition"].unique().tolist())
)

st.sidebar.subheader("Date Range")

min_date = events["event_date"].min().date()
max_date = events["event_date"].max().date()

start_date = st.sidebar.date_input(
    "Start Date",
    value=min_date,
    min_value=min_date,
    max_value=max_date,
)

end_date = st.sidebar.date_input(
    "End Date",
    value=max_date,
    min_value=min_date,
    max_value=max_date,
)

search_event = st.sidebar.text_input(
    "🔍 Search Event",
    placeholder="Enter event name...",
)

filtered = events.copy()

if category != "All":
    filtered = filtered[filtered["category_name"] == category]

if weather != "All":
    filtered = filtered[filtered["weather_condition"] == weather]

if start_date > end_date:
    st.sidebar.error("Start Date must be before or equal to End Date.")
    filtered = filtered.iloc[0:0]
else:
    filtered = filtered[
        (filtered["event_date"].dt.date >= start_date)
        & (filtered["event_date"].dt.date <= end_date)
    ]

if search_event:
    filtered = filtered[
        filtered["event_name"].str.contains(search_event, case=False, na=False)
    ]

st.sidebar.divider()
st.sidebar.subheader("📊 Quick Statistics")
st.sidebar.metric("Total Events", len(filtered))
st.sidebar.metric("Total Attendance", int(filtered["attendance_count"].sum()))
st.sidebar.metric(
    "Average Attendance",
    round(filtered["attendance_count"].mean(), 2) if len(filtered) else 0,
)
st.sidebar.metric(
    "Highest Attendance",
    int(filtered["attendance_count"].max()) if len(filtered) else 0,
)

st.subheader("Historical Events")

st.dataframe(filtered, width="stretch")

csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Data (CSV)",
    data=csv,
    file_name="filtered_events.csv",
    mime="text/csv",
)

st.markdown("### 📈 Dashboard Summary")
summary1, summary2, summary3 = st.columns(3)

with summary1:
    st.info(f"🎯 Total Attendance\n\n{int(filtered['attendance_count'].sum())}")

with summary2:
    st.success(f"📅 Categories\n\n{filtered['category_name'].nunique()}")

with summary3:
    busiest = filtered.loc[filtered['attendance_count'].idxmax(), 'event_name'] if len(filtered) else 'N/A'
    st.warning(f"🏆 Top Event\n\n{busiest}")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
<div class='metric-card'>
<h4>📅 Total Events</h4>
<h2>{len(filtered)}</h2>
</div>
""", unsafe_allow_html=True)

with col2:
    avg_attendance = round(filtered["attendance_count"].mean(), 2) if len(filtered) else 0
    st.markdown(f"""
<div class='metric-card'>
<h4>👥 Average Attendance</h4>
<h2>{avg_attendance}</h2>
</div>
""", unsafe_allow_html=True)

with col3:
    max_attendance = filtered["attendance_count"].max() if len(filtered) else 0
    st.markdown(f"""
<div class='metric-card'>
<h4>🏆 Maximum Attendance</h4>
<h2>{max_attendance}</h2>
</div>
""", unsafe_allow_html=True)

st.subheader("Attendance by Category")

category_chart = (
    filtered.groupby("category_name")["attendance_count"]
    .mean()
    .reset_index()
)

fig_category = px.bar(
    category_chart,
    x="category_name",
    y="attendance_count",
    color="attendance_count",
    title="Average Attendance by Category",
)
fig_category.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig_category, width="stretch")

st.subheader("Attendance by Weather")

weather_chart = (
    filtered.groupby("weather_condition")["attendance_count"]
    .mean()
    .reset_index()
)

fig_weather = px.pie(
    weather_chart,
    names="weather_condition",
    values="attendance_count",
    title="Attendance Distribution by Weather",
)
st.plotly_chart(fig_weather, width="stretch")

st.subheader("Attendance Trend Over Time")

trend_chart = (
    filtered.sort_values("event_date")
    .set_index("event_date")[["attendance_count"]]
)

fig_trend = px.line(
    trend_chart.reset_index(),
    x="event_date",
    y="attendance_count",
    markers=True,
    title="Attendance Trend Over Time",
)
fig_trend.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig_trend, width="stretch")

st.subheader("🏆 Top 5 Events by Attendance")

top_events = (
    filtered.sort_values("attendance_count", ascending=False)
    [["event_name", "attendance_count"]]
    .head(5)
)

st.dataframe(top_events, width="stretch")

st.subheader("Attendance Distribution")

line_chart = (
    filtered.set_index("event_name")[["attendance_count"]]
)

fig_distribution = px.histogram(
    filtered,
    x="attendance_count",
    nbins=10,
    title="Attendance Distribution",
)
fig_distribution.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
)
st.plotly_chart(fig_distribution, width="stretch")

st.divider()

st.info("💡 Tip: Use the filters on the left to analyze historical events before generating a new attendance prediction.")

st.header("Predict Attendance")

venue_capacity = st.number_input(
    "Venue Capacity",
    min_value=10,
    max_value=5000,
    value=200
)

is_weekend = st.selectbox(
    "Weekend",
    [0, 1]
)

is_holiday = st.selectbox(
    "Holiday",
    [0, 1]
)

month = st.slider(
    "Month",
    1,
    12,
    7
)

day = st.slider(
    "Day",
    1,
    31,
    15
)

start_hour = st.slider(
    "Start Hour",
    0,
    23,
    10
)

prediction_category = st.selectbox(
    "Prediction Category",
    sorted(events["category_name"].unique()),
    key="prediction_category"
)

prediction_day = st.selectbox(
    "Prediction Day of Week",
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    key="prediction_day"
)

prediction_weather = st.selectbox(
    "Prediction Weather",
    sorted(events["weather_condition"].unique()),
    key="prediction_weather"
)

if st.button("Predict Attendance"):
    model_input = pd.DataFrame([
        {
            "category_name": prediction_category,
            "day_of_week": prediction_day,
            "weather_condition": prediction_weather,
            "venue_capacity": venue_capacity,
            "is_weekend": is_weekend,
            "is_holiday": is_holiday,
            "month": month,
            "day": day,
            "start_hour": start_hour,
        }
    ])

    prediction = model.predict(model_input)[0]

    st.success(f"Predicted Attendance: {prediction:.0f} attendees")

    st.markdown("### 📋 Prediction Summary")

    summary_col1, summary_col2 = st.columns(2)

    with summary_col1:
        st.info(f"🤖 Model Used\n\n{MODEL_PATH.stem.replace('_', ' ').title()}")

    with summary_col2:
        confidence = "High" if prediction <= venue_capacity else "Review Capacity"
        st.info(f"📈 Prediction Status\n\n{confidence}")

    st.markdown("### 💡 Predictive Insights")

    occupancy_rate = (prediction / venue_capacity) * 100 if venue_capacity else 0

    if prediction > venue_capacity:
        st.error("⚠️ Predicted attendance exceeds venue capacity. Consider a larger venue or attendance controls.")
    elif occupancy_rate >= 85:
        st.warning("🔥 High turnout expected. Consider extra seating, staff, parking, and crowd management.")
    elif occupancy_rate >= 60:
        st.success("📈 Moderate-to-high turnout expected. Current venue capacity appears suitable.")
    else:
        st.info("📉 Lower turnout expected. Consider additional promotion or engagement activities.")

    st.progress(min(max(int(occupancy_rate), 0), 100))
    st.caption(f"Estimated venue occupancy: {occupancy_rate:.1f}%")
conn.close()