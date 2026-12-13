
import streamlit as st
import plotly.express as px

from common import load_data, apply_styles, show_banner

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI-HMM Weather Estimation",
    page_icon="🌦️",
    layout="wide"
)

# --------------------------------------------------
# SHARED STYLING AND DATASET
# --------------------------------------------------

apply_styles()
df = load_data()

# --------------------------------------------------
# OVERVIEW BANNER
# --------------------------------------------------

show_banner(
    "🌦️ AI-HMM Weather Estimation",
    "Explore historical weather patterns using a Hidden Markov Model"
)

# --------------------------------------------------
# KEY METRICS
# --------------------------------------------------

st.subheader("📊 Dashboard Overview")

total_cities = df["City"].nunique()
total_records = len(df)
average_temperature = df["Temperature"].mean()
total_states = df["Hidden_State"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("🏙️ Total Cities", total_cities)
col2.metric("📁 Total Records", f"{total_records:,}")
col3.metric("🌡️ Average Temperature", f"{average_temperature:.2f} °C")
col4.metric("🧠 Hidden States", total_states)

st.divider()

# --------------------------------------------------
# HISTORICAL TEMPERATURE GRAPH
# --------------------------------------------------

st.subheader("🌡️ Historical Temperature Trends")

global_temperature = (
    df.groupby("datetime")["Temperature"]
    .mean()
    .reset_index()
)

fig = px.line(
    global_temperature,
    x="datetime",
    y="Temperature",
    title="Average Temperature Across All Cities",
    labels={
        "datetime": "Date",
        "Temperature": "Temperature (°C)"
    }
)

fig.update_layout(height=420)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# HIDDEN STATE DISTRIBUTION
# --------------------------------------------------

st.subheader("🧠 Hidden State Distribution")

state_counts = (
    df["Hidden_State"]
    .value_counts()
    .sort_index()
    .reset_index()
)

state_counts.columns = ["Hidden_State", "Count"]

fig2 = px.bar(
    state_counts,
    x="Hidden_State",
    y="Count",
    color="Hidden_State",
    title="Distribution of Four Hidden Weather States",
    labels={
        "Hidden_State": "Hidden State",
        "Count": "Number of Records"
    }
)

fig2.update_layout(height=380)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# FOOTNOTE
# --------------------------------------------------

st.caption(
    "Historical weather data from 36 cities (2012–2017). "
    "Hidden states represent patterns identified by the HMM."
)
