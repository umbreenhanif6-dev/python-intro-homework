import json
import requests
import os 

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
response = requests.get(url, headers={"Authorization": f"Bearer {api_key}"})
data = response.json()["data"]["objects"]

for item in data[:10]:
    country = item.get("names", {}).get("common")
    print(country)
