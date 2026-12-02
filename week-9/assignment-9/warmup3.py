import json
import requests
import os 

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
response = requests.get(url, headers={"Authorization": f"Bearer {api_key}"})
data = response.json()["data"]["objects"]

with open("countries.json", "w") as file:
    json.dump(data, file)
path = "C:\\Umbreen\\python-intro-homework\\week-9\\assignment-9\\countries.json"

if os.path.exists(path):
    with open(path, "r") as file:
        data = json.load(file)

        for item in data[:10]:
            country = item.get("names", {}).get("common")
            print(country)
else: 
    print(f"File {path} does not exist.")