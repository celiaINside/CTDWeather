import streamlit as st  
import pandas as pd     # Used to work with tabular data
import numpy as np      # Helps generate random numbers
import plotly.express as px  # For interactive charts
import sqlite3 # To read from my existing weather database
from scatter_plot import create_scatter_plot

# Style coding to address layout and spacing
st.set_page_config(layout="wide")

st.markdown("""
    <style>
    .block-container {
        padding-top: 1rem;
    }

    div[data-testid="stDivider"] {
        margin-bottom: 0.5rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Read weather data from SQLite
conn = sqlite3.connect("./db/weather_db.db")

df = pd.read_sql_query("SELECT * FROM cities", conn)

conn.close()

# Convert temperature strings into numbers
df["Temperature"] = pd.to_numeric(
    df["Temperature"].astype(str).str.replace(
        r"[^\d.-]", "", regex=True
    ),
    errors="coerce"
)

# Create combined column for chart legend (color)
df["City & Conditions"] = df["City"] + ": " + df["Conditions"]

# Create resuable function to handle missing values
def display_value(value):
    if pd.isna(value):
        return "Data not available"
    return value

# Sidebar filters — this shows up in the sidebar for user interaction
st.sidebar.header('Filter Options')  # Sidebar title
selected_city = st.sidebar.selectbox('Select a City', df['City'])  # Dropdown to choose a city

# Filter the data based on the user's selection
filtered_df = df[df['City'] == selected_city]  # Show only the row that matches the selected city


# Main app content starts here
st.title("What's the Weather Where You Are?")  # Big title for the dashboard
st.subheader(f"Currently showing: {selected_city}")  # This shows what city the top line of data is referencing

# Display key numbers using metrics — side-by-side using columns
col1, col2, col3 = st.columns(3)  # Create three columns for layout
with col1:
    temp = filtered_df["Temperature"].iloc[0]
    st.metric(
    "Temperature",
    f"{temp:.0f}°F" if pd.notna(temp) else "Data not available"
)  # Show temp in a pretty format that will display properly even with a missing value instead of saying "nan *F"
with col2:
    st.metric('Conditions', display_value(filtered_df["Conditions"].iloc[0]))  # Show conditions similarly
with col3:
    wind = filtered_df["Wind"].iloc[0]
    st.metric("Wind", display_value(wind)
)

# Add a bar chart comparing all cities — gives full context beyond the filter
st.divider()

fig = px.bar(
    df, 
    x='City', 
    y=['Temperature'], 
    text=df["Temperature"].apply(lambda temp: f"{temp:.0f}°F"),
    title="Current Temperature by City", 
    color=("City")
  )  # Bar chart

fig.update_traces(
    textposition="inside",
    textfont_size=24
)

# Render the chart in the app
st.plotly_chart(fig)

# Here, i'm calling the function for my scatter plot (from a separate file) to appear now in my dashboard.
fig = create_scatter_plot()

st.plotly_chart(fig)

# Begin donut chart of current conditions across these cities.

fig = px.pie(
    df,
    names="City & Conditions",
    title="Weather Conditions Breakdown",
    hole=0.4
)

st.plotly_chart(fig)

# Here, I'm adding code that gives the user the ability to refresh the weather data. Basically, it runs my scraper program
# and then reruns the dashboard program to display the latest data.

import subprocess
import sys

if st.button("Refresh Weather"):
    with st.spinner("Getting the latest weather..."):
        result = subprocess.run(
            [sys.executable, "project_code.py"],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            st.success("Weather data updated!")
            st.rerun()
        else:
            st.error("Something went wrong while updating weather.")
            st.code(result.stderr)

st.text("Click to scrape the latest weather and update the database.")
