import pandas as pd
import streamlit as st

from common import load_data, apply_styles, show_banner

st.set_page_config(
    page_title="About HMM Model",
    page_icon="ℹ️",
    layout="wide"
)

apply_styles()
df = load_data()

st.sidebar.title("🌦️ AI-HMM Weather")
st.sidebar.caption("Weather Estimation Dashboard")

show_banner(
    "ℹ️ About the HMM Model",
    "Learn about the dataset, model configuration and weather estimation process"
)

# Introduction
st.subheader("🧠 What is a Hidden Markov Model?")

st.write(
    """
    A Hidden Markov Model (HMM) is a statistical model used to identify
    hidden patterns in sequential data.

    In this project, the HMM analyzes historical weather observations
    such as temperature, humidity, pressure, wind direction and wind speed.

    It identifies four hidden weather states based on patterns in these
    observations.
    """
)

st.divider()

# Model configuration
st.subheader("⚙️ Model Configuration")

model_details = {
    "Model Type": "Gaussian Hidden Markov Model",
    "Number of Hidden States": "4",
    "Covariance Type": "Diagonal",
    "Maximum Iterations": "50",
    "Random State": "42",
    "Observation Features": (
        "Temperature, Humidity, Pressure, Wind Direction, Wind Speed"
    )
}

for label, value in model_details.items():
    st.markdown(f"**{label}:** {value}")

st.divider()

# HMM Transition Analysis - NEW SECTION
st.subheader("🔄 HMM Transition Analysis")

st.write(
    """
    The transition matrix shows the probability of moving from
    one hidden weather state to another.

    It also helps us understand how likely the model is to remain
    in the same weather state.
    """
)

transition_matrix = [
    [0.939, 0.010, 0.027, 0.025],
    [0.017, 0.961, 0.005, 0.017],
    [0.027, 0.003, 0.971, 0.000],
    [0.034, 0.012, 0.000, 0.954]
]

transition_df = pd.DataFrame(
    transition_matrix,
    index=["State 0", "State 1", "State 2", "State 3"],
    columns=["State 0", "State 1", "State 2", "State 3"]
)

transition_df = transition_df * 100

st.markdown("**Transition Probability Matrix (%)**")

st.dataframe(
    transition_df.style.format("{:.1f}%"),
    use_container_width=True
)

st.markdown("**Transition Probability Visualization**")

st.bar_chart(
    transition_df,
    use_container_width=True
)

st.caption(
    "Rows represent the current state, while columns represent "
    "the next state. Diagonal values indicate the probability "
    "of remaining in the same state. Probabilities are based "
    "on sampled training observations, not consecutive hourly transitions."
)

st.divider()

# Dataset information
st.subheader("📁 Dataset Information")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Cities",
    df["City"].nunique()
)

col2.metric(
    "Total Records",
    f"{len(df):,}"
)

col3.metric(
    "Hidden States",
    df["Hidden_State"].nunique()
)

st.write(
    "**Dataset Period:** "
    f"{df['datetime'].min().date()} to {df['datetime'].max().date()}"
)

st.write(
    "**Dataset Source:** Historical Hourly Weather Data from Kaggle"
)

st.divider()

# Workflow
st.subheader("🔄 Project Workflow")

workflow = [
    "Collect historical weather data",
    "Clean and preprocess the dataset",
    "Select weather observation features",
    "Standardize the observation features",
    "Train the Gaussian Hidden Markov Model",
    "Identify hidden weather states",
    "Analyze and visualize the results using Streamlit"
]

for index, step in enumerate(workflow, start=1):
    st.markdown(f"**{index}.** {step}")

st.divider()

# Model limitations
st.subheader("⚠️ Model Limitations")

st.write(
    """
    - Hidden states represent patterns learned from historical observations.
    - The four states are not official weather classifications.
    - Results depend on the quality and coverage of the dataset.
    - This dashboard is designed for historical weather pattern analysis.
    - It is not a validated future-weather forecasting system.
    """
)

st.success(
    "The AI-HMM Weather Estimation project demonstrates how "
    "machine learning can identify hidden patterns in historical weather data."
)
