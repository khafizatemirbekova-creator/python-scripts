import requests
import json

from countryinfo import API

country_name = input("Country name:")

response = requests.get(
    API + country_name,
    params={
        "name" : country_name
    }
)

data = response.json()
country_data = data[0]
capital =country_data["capital"]
pop =country_data["population"]
iso =country_data["alpha3Code"]
borders =country_data["borders"]

print(f"""Name:{country_name},
Capital:{capital} ,
Population: {pop},
Code ISO:{iso}
Neighbors:{borders}""" )
