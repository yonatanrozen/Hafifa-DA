import json
import requests
URL = "https://api.open-meteo.com/v1/forecast"
GEDERA_LOC = {"latitude": 31.800328, "longitude": 34.782482}
response = requests.get(URL, params={"latitude": GEDERA_LOC["latitude"], "longitude": GEDERA_LOC["longitude"], "current_weather": True, "hourly": "temperature_2m"})
data = response.json()
current_temp = data["current_weather"]["temperature"]
current_wind_speed = data["current_weather"]["windspeed"]
print(f'''      This is the current weather report for Gedera, Israel:\n
            The current temperature in Gedera is {current_temp}°C.\n    
            The current wind speed is {current_wind_speed} km/h.\n''')

print(f'The average temperature in Gedera for the next 24 hours is {sum(data["hourly"]["temperature_2m"]) / len(data["hourly"]["temperature_2m"]):.2f}°C.\n')
