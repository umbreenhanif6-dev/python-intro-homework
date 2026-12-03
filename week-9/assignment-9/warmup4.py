"""
Write a script that wraps a requests.get() call in 
try/except requests.exceptions.RequestException to handle network errors.
 Also check the response status code — if it's not 200, print an
   error message instead of trying to parse the response.
Test it by using a URL you know will fail 
(e.g., https://thisurldoesnotexist.example.com). 
"""

import requests 
url = "https://thisurldoesnotexist.example.com"
try: 
    response = requests.get(url)
    response.raise_for_status()
    print("Success: ", response.status_code)
except requests.exceptions.RequestException as e:
    print("Error: Could not reach the server. Check your connection and try again.")