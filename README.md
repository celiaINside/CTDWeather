# CTDWeather
CTD Weather Around the World project

This program scrapes data from https://www.timeanddate.com/weather/ -- the current weather for the cities of New York (where I live) and Boston (where I'm from roughly).

Run the program (project_code.py) to get the current weather for these cities displayed as output, both as a dictionary and as a dataframe (easier to read).

Please note that multiple dependencies must be installed for program to function correctly. These are listed at the top, and read as follows:

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

