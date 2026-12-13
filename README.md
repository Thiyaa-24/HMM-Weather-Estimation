# 🌦️ AI-HMM Weather Estimation

## Project Overview

AI-HMM Weather Estimation is a weather analysis and estimation dashboard developed using a Hidden Markov Model (HMM) and Python.

The project analyzes historical weather observations from multiple cities and identifies hidden weather patterns using an HMM. An interactive Streamlit dashboard presents weather information, city-wise analysis, comparisons, and hidden weather states.

## 🎯 Project Objectives

- Analyze historical weather data from multiple cities.
- Apply a Hidden Markov Model to identify hidden weather patterns.
- Classify weather observations into four hidden states.
- Analyze weather conditions across different cities.
- Visualize weather patterns through an interactive dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- hmmlearn
- Matplotlib
- Jupyter Notebook

## 📊 Dataset Description

The project uses historical hourly weather data covering 36 cities.

**Dataset details:**
- Time period: October 2012 – November 2017
- Number of cities: 36
- Total processed records: 1,629,108
- Weather attributes:
  - Temperature
  - Humidity
  - Pressure
  - Weather Description
  - Wind Direction
  - Wind Speed

The processed dataset is hosted on Google Drive and downloaded by the application when required. It is not stored directly in this GitHub repository because of its large file size.

## 🧠 Hidden Markov Model (HMM)

A Hidden Markov Model is a probabilistic model used to identify hidden states from observable data.

Five numerical weather features are used as observations:

- Temperature
- Humidity
- Pressure
- Wind Direction
- Wind Speed

The model identifies four hidden weather states:

| Hidden State | Weather Pattern |
|---|---|
| State 0 | Mild & Humid |
| State 1 | Warm & Drier |
| State 2 | Very Cold |
| State 3 | Warm & Humid |

The model also uses transition probabilities to represent how weather states change over time.

## 📈 Dashboard Features

The dashboard contains five main sections:

1. **Overview** – Displays overall weather statistics and dataset information.
2. **City Analysis** – Provides detailed weather analysis for individual cities.
3. **City Comparison** – Compares weather conditions across selected cities.
4. **Hidden States** – Explores the four hidden weather states identified by the HMM.
5. **About Model** – Explains the HMM methodology and model information.

## 📁 Project Structure

```text
HMM-Weather-Estimation/
│
├── images/
│   └── weather_background.png
│
├── pages/
│   ├── 1_City_Analysis.py
│   ├── 2_City_Comparison.py
│   ├── 3_Hidden_States.py
│   └── 4_About_Model.py
│
├── Overview.py
├── common.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/Thiyaa-24/HMM-Weather-Estimation.git
```

### 2. Open the project folder

```bash
cd HMM-Weather-Estimation
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run Overview.py
```

## 🌐 Live Dashboard

[**Open AI-HMM Weather Estimation Dashboard**](https://hmm-weather-estimation-whxnyappppl6jakjylkuubgr.streamlit.app/)

## 👩‍💻 Project Information

- **Project Name:** AI-HMM Weather Estimation
- **Project Type:** College Academic Project
- **Domain:** Artificial Intelligence and Data Analytics
- **Algorithm:** Hidden Markov Model (HMM)
- **Deployment:** Streamlit Community Cloud

---

*This project demonstrates the application of Hidden Markov Models for analyzing historical weather observations and identifying hidden weather patterns through an interactive dashboard.*
