import json
import requests
from dotenv import load_dotenv
import os
#Declaring Constatnts
NASA_URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"
load_dotenv()
user_id = os.getenv("NASA_API_KEY")
query_params = {
    "api_key": user_id
}
response = requests.get(NASA_URL, params=query_params)
data = response.json()
print(f'Length of data: {len(data)}')
print(f'Keys in items: {list(data[0].keys())}')
print("\n\n\n")
print(f'{data[0]["title"]} \n\n {data[0]["explanation"]} \n\n {data[0]["url"]}')
