
import streamlit as st
import plotly.express as px
import pandas as pd

from common import load_data, apply_styles, show_banner, state_names

st.set_page_config(
    page_title="City Comparison",
    page_icon="⚖️",
    layout="wide"
)

apply_styles()
df = load_data()

st.sidebar.title("🌦️ AI-HMM Weather")
st.sidebar.caption("Weather Estimation Dashboard")

show_banner(
    "⚖️ City Comparison",
    "Compare historical weather conditions and hidden-state patterns between two cities"
)

# City selection
cities = sorted(df["City"].dropna().unique())

col1, col2 = st.columns(2)

with col1:
    city1 = st.selectbox(
        "Select First City",
        cities,
        index=0
    )

with col2:
    city2 = st.selectbox(
        "Select Second City",
        cities,
        index=1 if len(cities) > 1 else 0
    )

if city1 == city2:
    st.warning("Please select two different cities.")
    st.stop()

data1 = df[df["City"] == city1]
data2 = df[df["City"] == city2]

st.divider()

# Average weather comparison
st.subheader("📊 Average Weather Comparison")

metrics = [
    "Temperature",
    "Humidity",
    "Pressure",
    "Wind_Speed"
]

comparison = pd.DataFrame({
    "Weather Parameter": metrics,
    city1: [data1[m].mean() for m in metrics],
    city2: [data2[m].mean() for m in metrics]
})

st.dataframe(
    comparison.round(2),
    use_container_width=True,
    hide_index=True
)

# Parameter comparison chart
st.subheader("📈 Weather Parameter Comparison")

parameter = st.selectbox(
    "Choose Weather Parameter",
    metrics
)

chart_data = pd.DataFrame({
    "City": [city1, city2],
    "Average Value": [
        data1[parameter].mean(),
        data2[parameter].mean()
    ]
})

fig = px.bar(
    chart_data,
    x="City",
    y="Average Value",
    color="City",
    title=f"Average {parameter} Comparison",
    text_auto=".2f"
)

fig.update_layout(height=420)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Hidden state comparison
st.subheader("🧠 Hidden State Distribution Comparison")

state_data = pd.concat([
    data1.assign(City=city1),
    data2.assign(City=city2)
])

state_distribution = (
    state_data.groupby(["City", "Hidden_State"])
    .size()
    .reset_index(name="Count")
)

state_distribution["Percentage"] = (
    state_distribution.groupby("City")["Count"]
    .transform(lambda x: x / x.sum() * 100)
)

state_distribution["State Name"] = (
    state_distribution["Hidden_State"].map(state_names)
)

fig2 = px.bar(
    state_distribution,
    x="State Name",
    y="Percentage",
    color="City",
    barmode="group",
    title="Hidden Weather State Distribution (%)",
    labels={"Percentage": "Percentage of Records"}
)

fig2.update_layout(height=430)
st.plotly_chart(fig2, use_container_width=True)

st.caption(
    "Comparison is based on the available historical weather records "
    "for the selected cities."
)
