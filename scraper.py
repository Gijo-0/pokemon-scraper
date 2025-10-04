import requests
from bs4 import BeautifulSoup
import csv

URL = "https://pokemondb.net/pokedex/national"
response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

pokemon_data = []

# Cada Pokémon está dentro de uma div chamada 'infocard'
cards = soup.select("div.infocard")

for card in cards:
    number = card.small.text.strip("#")  # número do pokémon
    name = card.select_one("a.ent-name").text.strip()  # nome do pokémon
    link = "https://pokemondb.net" + card.select_one("a.ent-name")["href"]  # link
    pokemon_data.append([number, name, link])

# Salvar em CSV
with open("pokemon.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Número", "Nome", "Link"])
    writer.writerows(pokemon_data)

print("Scraping finalizado! Dados salvos em pokemon.csv")
