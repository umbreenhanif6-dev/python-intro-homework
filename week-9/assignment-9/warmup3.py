import requests

url ="https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
response = requests.get(url)
data = response.json()["data"]["objects"]

for item in range(10):
    country = data[item]["names"]["common"]
    print(country)