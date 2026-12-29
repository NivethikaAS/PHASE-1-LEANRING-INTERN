import requests
base_url = "https://pokeapi.co/api/v2/pokemon/"

def get_pokemon_data(pokemon_name):
    response=requests.get(base_url + pokemon_name.lower())
    if response.status_code == 200:
        return response.json()

data=get_pokemon_data("pikachu")
print(data['name'])
print(data['abilities'][0]['ability']['name'])
print(data['types'][0]['type']['name'])