import json
import requests
URL = "https://api.open-meteo.com/v1/forecast"
GEDERA_LOC = {"latitude": 31.800328, "longitude": 34.782482}
response = requests.get(URL, params={"latitude": GEDERA_LOC["latitude"], "longitude": GEDERA_LOC["longitude"], "current_weather": True})
data = response.json()
print(json.dumps(data, indent=4))