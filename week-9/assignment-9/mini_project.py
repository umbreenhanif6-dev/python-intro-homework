import os
import sys
import requests
import json

try:
    url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    response = requests.get(url, headers={"Authorization": f"Bearer {api_key}"})
    response.raise_for_status()
    info = response.json()
    print(f"Success: {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Error occurred: {e}")
    sys.exit(1)


c_list = []

for item in info["data"]["objects"]:
    name = item.get("names", {}).get("common")
    capitals = item.get("capitals", [])
    capital = capitals[0] if capitals else "N/A"
    region = item.get("region")
    population = item.get("population")

    c_list.append({
        "name": name,
        "capital": capital,
        "region": region,
        "population": population
    })

def country_explorer():
    while True:      
        print("=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
    
        choice = int(input("Choose an option (1-3): "))
        

        if choice == 1:
            guess = input("Enter the country name to search: ").lower()
            found = False 
            for country in c_list:
                if guess in country["name"]:
                    found = True 
                    break
            if found: 
                print(f"Name: {country['name']}, Capital: {country['capital']}, Region: {country['region']}, Population: {country['population']}")
            else: 
                print("Country not found. Try again")

        elif choice == 2:
            filter_region = input("Enter the region to filter by (e.g., Europe, Asia): ").lower()
            filtered_countries = [country for country in c_list if country['region'].lower() == filter_region]

            if filtered_countries:
                swapped = True 
                while swapped:
                    swapped = False
                    for i in range(len(filtered_countries) - 1):
                        if filtered_countries[i]['population'] < filtered_countries[i + 1]['population']: 
                            filtered_countries[i], filtered_countries[i + 1] = filtered_countries[i + 1], filtered_countries[i]
                            swapped = True

                print(f"Countries in {filter_region} sorted by population:")
                for country in filtered_countries:
                    print(f"{country["name"]}")
                     
            else:
                print("No countries found in that region.")
            
        elif choice == 3:
            print("Exiting Country Explorer.")
            break

        else:
            print("Invalid option. Please try again.")
country_explorer()