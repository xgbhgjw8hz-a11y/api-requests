import requests

print("bienvenido a la pokedex")
print("dime el nombre del pokemon que deseas buscar")

pokemon_user = str(input("> ")).lower()

url=f"https://pokeapi.co/api/v2/pokemon/{pokemon_user}"

response = requests.get(url)

print(response)

data = response.json()

tipos = [tipo["type"]["name"] for tipo in data["types"]]

print(f"""
Nombre: {data["name"]}
Altura: {data["height"]}
Peso: {data["weight"]}
Tipo: {" - ".join(tipos)}
""")