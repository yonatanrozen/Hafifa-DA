import json
import requests
URL = "https://api.open-meteo.com/v1/forecast"
response = requests.get(URL, params={ "latitude": 31.800328, "longitude": 34.782482, "current_weather": True, "hourly": "temperature_2m" })
data = response.json()
print(f'The current temperature in Gedera is {data["current_weather"]["temperature"]}°C.\nThe current wind speed is {data["current_weather"]["windspeed"]} km/h.\n')
average_temperature = sum(data["hourly"]["temperature_2m"]) / len(data["hourly"]["temperature_2m"])
print(f'The average temperature in Gedera for the next 24 hours is {average_temperature:.2f}°C.\n')