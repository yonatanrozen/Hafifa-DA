import requests
import json
response = requests.get("https://api.tvmaze.com/singlesearch/shows?q=Breaking+Bad")
print(response.status_code )
print("\nNext Question\n")
data = response.json()   
print(data["network"]["name"])
print("\nNext Question\n")
payload = {"first_name" : "Johnny", "role" : "Data Analyst", "city" : "Tel Aviv"}
print(json.dumps(payload, indent=2))
response = requests.post("https://httpbin.org/post", json=payload)
print(response.status_code)
post_data = response.json()
print(json.dumps(post_data, indent=2))
print("\nNext Question\n")
print(post_data['headers']['Content-Type'])



