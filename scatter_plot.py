import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
import plotly.express as px

# I'm creating a function here that can be easily imported by my dashboard code file.
def create_scatter_plot(df):

    # # Connect to database (NOTE: REMOVED to allow streamlit to show plot with filtered city)
    # conn = sqlite3.connect("./db/weather_db.db")

    # Query the database (NOTE: REMOVED to allow streamlit to show plot with filtered city)
    # df = pd.read_sql_query("SELECT * FROM cities", conn)

    # Must convert Temperature to numeric values before plotting. Note: I updated this code to be more expansive and equal to the data
    # cleaning that happens in my streamlit app.
    df["Temperature"] = pd.to_numeric(
    df["Temperature"].astype(str).str.replace(
        r"[^\d.-]", "", regex=True
    ),
    errors="coerce"
)

    # Create visualization
    fig = px.scatter(df, x="City", y="Temperature",
                     title="Current Temperature of Selected City (Scatter Plot Style)")

    fig.update_yaxes(range=[0, 100])

    # conn.close()

    return fig
