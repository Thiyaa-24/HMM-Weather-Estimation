
import streamlit as st
import plotly.express as px

from common import (
    load_data,
    apply_styles,
    show_banner,
    state_names,
    state_descriptions
)

st.set_page_config(
    page_title="City Analysis",
    page_icon="🏙️",
    layout="wide"
)

apply_styles()
df = load_data()

st.sidebar.title("🌦️ AI-HMM Weather")
st.sidebar.caption("Weather Estimation Dashboard")

show_banner(
    "🏙️ City Analysis",
    "Explore historical weather conditions and hidden states for individual cities"
)

# City selection
cities = sorted(df["City"].dropna().unique())

selected_city = st.selectbox(
    "Select a City",
    cities
)

city_data = df[df["City"] == selected_city].copy()

# Date filtering
min_date = city_data["datetime"].min().date()
max_date = city_data["datetime"].max().date()

date_range = st.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) == 2:
    start_date, end_date = date_range

    city_data = city_data[
        (city_data["datetime"].dt.date >= start_date) &
        (city_data["datetime"].dt.date <= end_date)
    ]

if city_data.empty:
    st.warning("No weather records are available for this selection.")
    st.stop()

st.divider()

# Weather metrics
st.subheader("📊 Weather Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🌡️ Avg Temperature",
    f"{city_data['Temperature'].mean():.2f} °C"
)

col2.metric(
    "💧 Avg Humidity",
    f"{city_data['Humidity'].mean():.2f} %"
)

col3.metric(
    "🌬️ Avg Wind Speed",
    f"{city_data['Wind_Speed'].mean():.2f}"
)

col4.metric(
    "🌡️ Avg Pressure",
    f"{city_data['Pressure'].mean():.2f} hPa"
)

st.divider()

# Historical weather parameter
st.subheader("📈 Historical Weather Trends")

parameter = st.selectbox(
    "Choose Weather Parameter",
    [
        "Temperature",
        "Humidity",
        "Pressure",
        "Wind_Speed"
    ]
)

parameter_labels = {
    "Temperature": "Temperature (°C)",
    "Humidity": "Humidity (%)",
    "Pressure": "Pressure (hPa)",
    "Wind_Speed": "Wind Speed"
}

fig = px.line(
    city_data.sort_values("datetime"),
    x="datetime",
    y=parameter,
    title=f"{parameter_labels[parameter]} - {selected_city}",
    labels={
        "datetime": "Date",
        parameter: parameter_labels[parameter]
    }
)

fig.update_layout(height=430)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Hidden state distribution
st.subheader("🧠 Hidden State Distribution")

state_counts = (
    city_data["Hidden_State"]
    .value_counts()
    .sort_index()
    .reset_index()
)

state_counts.columns = ["Hidden_State", "Count"]

state_counts["State Name"] = state_counts["Hidden_State"].map(
    state_names
)

fig2 = px.pie(
    state_counts,
    names="State Name",
    values="Count",
    title=f"Weather Pattern Distribution - {selected_city}"
)

fig2.update_layout(height=420)
st.plotly_chart(fig2, use_container_width=True)

# State descriptions
st.subheader("🌦️ Weather State Interpretations")

for state, name in state_names.items():
    st.markdown(
        f"**{name}:** {state_descriptions[state]}"
    )
