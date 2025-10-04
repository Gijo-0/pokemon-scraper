Pokémon Web Scraper

Este projeto é um Web Scraper que coleta informações da Pokedex Nacional no site https://pokemondb.net/pokedex/national
.

Funcionalidades:

Captura o número, nome e link da página de cada Pokémon.

Exporta os dados para um arquivo chamado pokemon.csv.



Estrutura do projeto:
pokemon-scraper/

scraper.py (Código principal)

requirements.txt (Dependências)

README.txt (Este arquivo)

Como executar:

Faça o download ou clone do repositório:
git clone https://github.com/Gijo-0/pokemon-scraper.git

cd pokemon-scraper
(Se for upload manual, basta baixar os arquivos.)

Instale as dependências:
pip install -r requirements.txt

Execute o scraper:
python scraper.py

Verifique o arquivo gerado:
pokemon.csv conterá todas as informações coletadas.

Exemplo de saída (pokemon.csv):
Número,Nome,Link
1,Bulbasaur,https://pokemondb.net/pokedex/bulbasaur

2,Ivysaur,https://pokemondb.net/pokedex/ivysaur

3,Venusaur,https://pokemondb.net/pokedex/venusaur

4,Charmander,https://pokemondb.net/pokedex/charmander

...

Dependências:

requests

beautifulsoup4