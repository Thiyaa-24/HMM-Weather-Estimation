
import streamlit as st
import pandas as pd
import base64
import gdown
import tempfile
from pathlib import Path

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "weather_hmm_results.csv"
IMAGE_PATH = BASE_DIR / "images" / "weather_background.png"


# --------------------------------------------------
# LOAD WEATHER DATASET
# --------------------------------------------------

@st.cache_data
def load_data():

    # Download dataset from Google Drive if not available
    if not DATA_PATH.exists():
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        file_id = "1caGEmC1-vjZSGK7iUvJKmANA1Oydh7KI"

        downloaded_file = gdown.download(
            id=file_id,
            output=str(DATA_PATH),
            quiet=False
        )

        if downloaded_file is None or not DATA_PATH.exists():
            raise RuntimeError(
                "Unable to download the weather dataset from Google Drive."
            )

    df = pd.read_csv(DATA_PATH)

    df["datetime"] = pd.to_datetime(df["datetime"])
    df["Hidden_State"] = df["Hidden_State"].astype(int)

    return df


# --------------------------------------------------
# HIDDEN STATE NAMES
# --------------------------------------------------

state_names = {
    0: "State 0 - Mild & Humid",
    1: "State 1 - Warm & Drier",
    2: "State 2 - Very Cold",
    3: "State 3 - Warm & Humid"
}

state_descriptions = {
    0: "Mild, relatively humid and higher-pressure conditions.",
    1: "Warm, drier conditions with faster winds.",
    2: "Very cold, moderately humid and higher-pressure conditions.",
    3: "Warm and highly humid conditions."
}


# --------------------------------------------------
# DASHBOARD STYLING
# --------------------------------------------------

def apply_styles():

    # MAIN BACKGROUND IMAGE

    background_style = ""

    if IMAGE_PATH.exists():

        with open(IMAGE_PATH, "rb") as image_file:
            encoded_image = base64.b64encode(
                image_file.read()
            ).decode()

        background_style = f"""
        .stApp {{
            background-image:
                linear-gradient(
                    rgba(244, 247, 251, 0.70),
                    rgba(244, 247, 251, 0.70)
                ),
                url("data:image/png;base64,{encoded_image}");

            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        """

    # MAIN CSS

    st.markdown(
        f"""
        <style>

        /* MAIN BACKGROUND */

        .stApp {{
            background-color: #f4f7fb;
        }}

        {background_style}

        .block-container {{
            padding-top: 1.5rem !important;
            padding-bottom: 1.5rem !important;
        }}

        [data-testid="stHeader"] {{
            background: transparent;
        }}


        /* SIDEBAR BACKGROUND */

        section[data-testid="stSidebar"] {{
            background: linear-gradient(
                180deg,
                #0f172a 0%,
                #142c52 100%
            );
        }}

        section[data-testid="stSidebar"] * {{
            color: #ffffff;
        }}


        /* WEATHER LOGO ICON */

        [data-testid="stSidebarNav"]::before {{
            content: "🌦️";
            display: block;
            width: 100%;
            text-align: center;
            font-size: 48px;
            line-height: 1.3;
            padding-top: 18px;
            padding-bottom: 8px;
        }}


        /* WEATHER LOGO WORDING
           POSITIONED ABOVE PAGE NAMES */

        [data-testid="stSidebarNav"] > ul::before {{
            content: "AI-HMM\\A WEATHER ESTIMATION";
            display: block;
            white-space: pre-line;
            text-align: center;
            font-size: 16px;
            font-weight: 800;
            letter-spacing: 1.5px;
            line-height: 1.7;
            color: #7dd3fc;
            padding: 0 8px 18px 8px;
        }}


        /* HIDE OLD PAGE BRANDING */

        section[data-testid="stSidebar"] h1 {{
            display: none !important;
        }}

        section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{
            display: none !important;
        }}


        /* SIDEBAR NAVIGATION */

        [data-testid="stSidebarNav"] {{
            padding-top: 0 !important;
        }}

        [data-testid="stSidebarNav"] > ul {{
            margin-top: 0 !important;
            padding-top: 0 !important;
        }}

        [data-testid="stSidebarNav"] a {{
            padding: 0.85rem 0.9rem !important;
            margin: 0.3rem 0.5rem !important;
            border-radius: 11px !important;

            font-size: 1rem !important;
            font-weight: 600 !important;

            transition: all 0.2s ease;
        }}


        /* ACTIVE PAGE */

        [data-testid="stSidebarNav"] a[aria-current="page"] {{
            background: linear-gradient(
                100deg,
                #1677b9,
                #2878a8
            ) !important;

            border-left: 4px solid #7dd3fc !important;
        }}


        /* HOVER EFFECT */

        [data-testid="stSidebarNav"] a:hover {{
            background-color: #334e70 !important;
        }}


        /* NAVIGATION DIVIDER */

        [data-testid="stSidebarNav"] hr {{
            border-color: #475569 !important;
        }}


        /* SIDEBAR BOTTOM DESIGN */

        .sidebar-footer {{
            position: fixed;
            bottom: 18px;
            left: 0;
            width: 303px;
            max-width: 303px;
            box-sizing: border-box;
            text-align: center;
            padding: 0 15px 12px 15px;
            z-index: 999;
            pointer-events: none;
        }}

        .sidebar-waves {{
            width: 100%;
            height: 65px;
            margin: 0 auto 12px auto;

            background:
                radial-gradient(
                    ellipse at 25% 100%,
                    #2878a8 0%,
                    #2878a8 48%,
                    transparent 50%
                ),
                radial-gradient(
                    ellipse at 75% 110%,
                    #1d5b8d 0%,
                    #1d5b8d 55%,
                    transparent 57%
                );

            opacity: 0.95;
        }}

        .sidebar-footer p {{
            color: #e2e8f0 !important;
            font-size: 14px;
            font-style: italic;
            line-height: 1.6;
            margin: 0;
        }}


        /* MAIN PAGE BANNER */

        .main-banner {{
            background: linear-gradient(
                120deg,
                #142c52,
                #2878a8
            );

            padding: 25px;
            border-radius: 14px;

            color: white;
            margin-bottom: 22px;
        }}

        .main-banner h1 {{
            color: white;
            margin-bottom: 5px;
        }}

        .main-banner p {{
            color: #e2e8f0;
            margin-bottom: 0;
        }}


        /* METRIC CARDS */

        .metric-card {{
            background-color: white;
            padding: 18px;

            border-radius: 12px;
            border: 1px solid #e2e8f0;

            box-shadow: 0 2px 7px rgba(0,0,0,0.04);
        }}

        .metric-label {{
            color: #64748b;
            font-size: 14px;
        }}

        .metric-value {{
            color: #142c52;
            font-size: 25px;
            font-weight: 700;
        }}


        /* HEADINGS */

        h1, h2, h3 {{
            color: #142c52;
        }}


        /* STREAMLIT METRICS */

        [data-testid="stMetric"] {{
            background-color: white;

            padding: 14px;
            border-radius: 10px;

            border: 1px solid #e2e8f0;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

    # SIDEBAR FOOTER

    st.sidebar.markdown(
        """
        <div class="sidebar-footer">
            <div class="sidebar-waves"></div>
            <p>
                AI for a Smarter<br>
                Weather Tomorrow
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# REUSABLE PAGE BANNER
# --------------------------------------------------

def show_banner(title, description):

    st.markdown(
        f"""<div class="main-banner">
<h1>{title}</h1>
<p>{description}</p>
</div>""",
        unsafe_allow_html=True
    )
