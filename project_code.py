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

boston = driver.find_element(
    By.XPATH,
    "//tr[.//a[contains(@href, '/weather/usa/boston')]]")

new_york = driver.find_element(
    By.XPATH,
    "//tr[.//a[contains(@href, '/weather/usa/new-york')]]")

boston_data = boston.find_elements(By.TAG_NAME, "td")
new_york_data = new_york.find_elements(By.TAG_NAME, "td")

# print([cell.text for cell in boston_data])
# print([cell.text for cell in new_york_data])

weather_results = []

for city, row in [('Boston', boston_data), ('New York', new_york_data)]:
    weather = {
        'City': city,
        'Country': row[1].text,
        'Conditions': row[2].text,
        'Temperature': row[4].text,
        'Wind': row[5].text,
        'Local Time': row[6].text
    }

    weather_results.append(weather)

# print(weather_results)

# The above code needs modifying after adjusting something in the following Data Cleaning stage. Basically, Conditons code will change.

# Data Cleaning & Transformation begins

weather_results = []

for city, row in [('Boston', boston_data), ('New York', new_york_data)]:
    condition = row[2].find_element(By.TAG_NAME, "title").get_attribute("textContent")

    weather = {
        'City': city,
        'Country': row[1].text,
        'Conditions': condition,
        'Temperature': row[4].text,
        'Wind': row[5].text,
        'Local Time': row[6].text
    }

    weather_results.append(weather)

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
