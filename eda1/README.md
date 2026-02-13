# Food Delivery Performance Analysis Dashboard 🍔

## 📋 Overview
This project is a high-performance **Explanatory Data Analysis (EDA) Dashboard** for food delivery data. It transforms raw delivery logs into actionable insights using a premium, dark-themed user interface. 

The dashboard is designed to replicate the sophisticated visual style of top-tier analytics platforms (inspired by Airline Delay Analysis tools), focusing on key performance indicators (KPIs) like delivery times, delay causes, and restaurant efficiency.

## ✨ Key Features

- **📊 Modern Dark UI**: A sleek, card-based interface built with **Streamlit** that offers a professional analytics experience.
- **⏱️ Real-time KPIs**: Instantly view Total Orders, Average Delivery Duration, On-Time Delivery Rates, and Severe Delay percentages.
- **🔍 Deep Dive Insights**:
    - **Delay Distribution**: Histogram analysis of delivery time spread.
    - **Delay Reasons**: Breakdown of delay causes (Traffic, Weather, Prep Time) using interactive donut charts.
    - **Restaurant Benchmarking**: Compare fastest vs. slowest performing restaurants.
    - **Temporal Trends**: Analyze how delivery performance fluctuates by hour of the day.
- **🎲 Custom Data Generation**: Includes a robust script (`generate_data.py`) to create realistic synthetic datasets with built-in logic for delays and constraints.

## 🛠️ Technologies Used
- **Python 3.11+**
- **Streamlit**: Web application framework.
- **Pandas**: Data manipulation and analysis.
- **Plotly**: Interactive, high-quality visualizations.

## 🚀 How to Run

1. **Install Dependencies**:
   ```bash
   pip install streamlit pandas plotly
   ```

2. **Generate Data** (Optional - data is already included):
   ```bash
   python generate_data.py
   ```

3. **Launch the Dashboard**:
   ```bash
   streamlit run app.py
   ```

## 📂 Project Structure
- `app.py`: Main Streamlit application file containing the dashboard logic and UI.
- `generate_data.py`: Script to generate the synthetic `food_delivery_data.csv`.
- `eda_analysis.py`: Standalone script for static EDA and plot generation.
- `architecture.md`: System architecture flowchart (Mermaid diagram).
