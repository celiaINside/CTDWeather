# Web Scraping begins

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

import glob
import sqlalchemy as sa
import sqlite3
import os
db_path = "./db/weather_db.db"

driver.get("https://www.timeanddate.com/weather/")

# boston = driver.find_element(
#     By.XPATH,
#     "//tr[.//a[contains(@href, '/weather/usa/boston')]]")

# new_york = driver.find_element(
#     By.XPATH,
#     "//tr[.//a[contains(@href, '/weather/usa/new-york')]]")

# boston_data = boston.find_elements(By.TAG_NAME, "td")
# new_york_data = new_york.find_elements(By.TAG_NAME, "td")

# Creating a list of cities below and modifying code to more easily include more cities
# than just the original two with which I started as seen above.
cities = {
    "boston": "Boston",
    "new-york": "New York",
    "washington-dc": "Washington D.C.",
    "philadelphia": "Philadelphia"
}
weather_results = []

for city in cities:
    row = driver.find_element(
        By.XPATH,
        f"//tr[.//a[contains(@href, '/weather/usa/{city}')]]"
    )

    row_data = row.find_elements(By.TAG_NAME, "td")

# The loop below finds my listed cities and then Data Cleaning begins. Cleaning happens
# when I find the text value associated with Condition and utilize that instead of the
# image symbol shown in the table. Then, I do some more text conversions. 
# I also am normalizing missing values w/ a function below.

def clean_value(value):
    if value is None:
        return None

    value = value.strip()

    if value == "" or "not available" in value.lower() or value in ["N/A", "--"]:
        return None

    return value

weather_results = []

for city_slug, city_name in cities.items():

    row = driver.find_element(
        By.XPATH,
        f"//tr[.//a[contains(@href, '/weather/usa/{city_slug}')]]"
    )

    row_data = row.find_elements(By.TAG_NAME, "td")

    condition = row_data[2].find_element(
        By.TAG_NAME, "title"
    ).get_attribute("textContent")

    weather = {
        'City': city_name,
        'Country': clean_value(row_data[1].text),
        'Conditions': clean_value(condition),
        'Temperature': clean_value(row_data[4].text),
        'Wind': clean_value(row_data[5].text),
        'Local Time': clean_value(row_data[6].text)
    }

    weather_results.append(weather)

# Begin to convert to DataFrame.

print(weather_results)

df = pd.DataFrame(weather_results)

# Dropping duplicates just in case this issue arises.
df = df.drop_duplicates()

df.to_csv('weather_results.csv', index=False)

print(df)

# Database work begins. First, make sure the database directory exists
os.makedirs("./db", exist_ok=True)

# Create a database engine to import csv tables into its own table in a SQLite database
engine = sa.create_engine('sqlite:///db/weather_db.db')

# Connect to SQLite database
with sqlite3.connect("./db/weather_db.db") as conn:

    # Write DataFrame to a SQLite table
    df.to_sql("cities", conn, if_exists="replace", index=False)

    print("Weather data successfully imported into SQLite!")
