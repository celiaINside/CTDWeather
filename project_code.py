from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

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
        'Conditions': row[3].text,
        'Temperature': row[4].text,
        'Wind': row[5].text,
        'Local Time': row[6].text
    }

    weather_results.append(weather)

print(weather_results)

df = pd.DataFrame(weather_results)
df.to_csv('weather_results.csv', index=False)