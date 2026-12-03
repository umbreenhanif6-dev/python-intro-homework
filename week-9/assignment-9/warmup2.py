"""
Using the same API from Warmup 1, access and print just the name and age fields from the response.
Then try accessing a key that doesn't exist (e.g., "birthday") — use .get() to avoid a KeyError and print a fallback message instead. 
The example below shows the format — the predicted age comes from a live API and will differ, and your fallback wording is your own:

Name: michael
Predicted age: 40
Birthday: Not available
"""

import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)
data = response.json()
print("API response:", data)

print("Name:", data['name'])
print("Predicted age:", data['age'])

for i in range(1):
    key_name = input("What category are you looking for? ")
    name = data.get(key_name)

    if name is None:
        print("Not available.")
    else:
        print(f"{key_name}: {name}")

print(response.headers.get("X-Rate-Limit-Reset"))