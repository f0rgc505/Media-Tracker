import os
import requests

key = os.environ.get("TMDB_API_KEY")
print("Key found:", bool(key))

response = requests.get(
    "https://api.themoviedb.org/3/search/movie",
    params={"api_key": key, "query": "John Wick"},
    timeout=10,
)
print("Status:", response.status_code)
print(response.json()["results"][0]["title"])