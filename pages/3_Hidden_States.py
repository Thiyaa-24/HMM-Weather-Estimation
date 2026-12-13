
import streamlit as st
import plotly.express as px
import pandas as pd

from common import (
    load_data,
    apply_styles,
    show_banner,
    state_names,
    state_descriptions
)

st.set_page_config(
    page_title="Hidden States",
    page_icon="🧠",
    layout="wide"
)

apply_styles()
df = load_data()

st.sidebar.title("🌦️ AI-HMM Weather")
st.sidebar.caption("Weather Estimation Dashboard")

show_banner(
    "🧠 Hidden Weather States",
    "Understand the four hidden weather patterns identified by the HMM"
)

# State descriptions and icons
state_icons = {
    0: "🌤️",
    1: "☀️",
    2: "❄️",
    3: "🌧️"
}

st.subheader("🌦️ Four Identified Weather Patterns")

columns = st.columns(2)

for state in range(4):
    with columns[state % 2]:
        state_data = df[df["Hidden_State"] == state]

        with st.container(border=True):
            st.markdown(
                f"### {state_icons[state]} {state_names[state]}"
            )

            st.write(state_descriptions[state])

            st.metric(
                "Number of Records",
                f"{len(state_data):,}"
            )

            st.metric(
                "Average Temperature",
                f"{state_data['Temperature'].mean():.2f} °C"
            )

st.divider()

# Overall state distribution
st.subheader("📊 Overall Hidden State Distribution")

state_counts = (
    df["Hidden_State"]
    .value_counts()
    .sort_index()
    .reset_index()
)

state_counts.columns = ["Hidden_State", "Count"]

state_counts["State Name"] = (
    state_counts["Hidden_State"].map(state_names)
)

fig = px.pie(
    state_counts,
    names="State Name",
    values="Count",
    title="Distribution of Hidden Weather States",
    hole=0.35
)

fig.update_layout(height=430)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# Average weather characteristics
st.subheader("📋 Average Weather Characteristics by State")

state_means = (
    df.groupby("Hidden_State")[
        ["Temperature", "Humidity", "Pressure", "Wind_Speed"]
    ]
    .mean()
    .reset_index()
)

state_means["State Name"] = (
    state_means["Hidden_State"].map(state_names)
)

state_means = state_means[
    [
        "State Name",
        "Temperature",
        "Humidity",
        "Pressure",
        "Wind_Speed"
    ]
]

st.dataframe(
    state_means.round(2),
    use_container_width=True,
    hide_index=True
)

st.info(
    "These state descriptions are interpretations of the average "
    "weather characteristics identified by the HMM. They are not "
    "official meteorological classifications."
)
