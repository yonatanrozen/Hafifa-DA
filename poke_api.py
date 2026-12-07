import json
import requests
response = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu")
data = response.json()
key_list = data.keys()
print(f'Pikachu\'s weight is {data["weight"]} kg. \nPikachu\'s height is {data["height"]} m.\n')
abilities_list = []
x = 1
for ability  in data["abilities"]:
    if ability["ability"]["name"] in data["abilities"]:
        pass
    else:
        print(f'Pikachu\'s ability number {x} is {ability["ability"]["name"]}.')
        abilities_list.append(ability["ability"]["name"])
        x += 1
