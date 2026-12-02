
import requests
api_key = "age_key"
url = "https://api.agify.io/?name=michael"
response = requests.get(url)
status_code = response.status_code


print(f"Status code: {status_code}\nResponse: {response.json()}")
