import requests

choice=input("What pokemon? ")
pokemon = requests.get(
	f"https://pokeapi.co/api/v2/pokemon/{choice.strip().lower()}"
).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer

print(pokemon["types"][0]["type"]["name"])
print(pokemon["abilities"][0]["ability"]["name"])
print("5 fun facts about the pokemon:")
print(f"1. The Pokemon's name is: {pokemon['name']}")
print(f"2. The Pokemon's height is: {pokemon['height']}")
print(f"3. The Pokemon's weight is: {pokemon['weight']}")
print(f"4. The pokemon's order is: {pokemon['order']}")
print(f"5. The pokemon's id is: {pokemon['id']}")