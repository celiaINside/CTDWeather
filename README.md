# CTDWeather project
What's the Weather Where You Are?

This program scrapes data from https://www.timeanddate.com/weather/ and gathers the current weather for a handful of Eastern
USA cities: NYC, Boston, Philadelphia, and Washington D.C.

Run the program (project_code.py) to get the current weather for these cities displayed as output and saved to an SQL database.
Then, run the streamlit_app.py file to access the dashboard.
Here's a preview of my Streamlit dashboard:

![Screenshot of my Streamlit weather dashboard](images/weather_dashboard.jpeg)

Inside the dashboard, you can use the dropdown menu in the sidebar to get the current weather (temperature, conditions, wind) for the chosen cities. You can also Refresh Data via a button at the bottom of the page to get realtime data.

Please note that multiple dependencies must be installed for the project_code program to function correctly. These are listed at the top of the file, and read as follows:

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

import glob
import sqlalchemy as sa
import sqlite3
import os

The following dependencies must be installed for the streamlit_app program to function correctly:

import streamlit as st  
import pandas as pd     # Used to work with tabular data
import numpy as np      # Helps generate random numbers
import plotly.express as px  # For interactive charts
import sqlite3 # To read from my existing weather database
from scatter_plot import create_scatter_plot

import subprocess
import sys

Last, the scatter_ploy file requires these dependencies:

import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
import plotly.express as px