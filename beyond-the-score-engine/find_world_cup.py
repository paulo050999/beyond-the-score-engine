import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_FOOTBALL_KEY")
BASE_URL = "https://v3.football.api-sports.io"

headers = {
    "x-apisports-key": API_KEY
}

params = {
    "search": "World Cup"
}

response = requests.get(
    f"{BASE_URL}/leagues",
    headers=headers,
    params=params,
    timeout=20
)

data = response.json()

print("Status:", response.status_code)
print("Erros:", data.get("errors"))
print("Resultados:", data.get("results"))

for item in data.get("response", []):
    league = item.get("league", {})
    country = item.get("country", {})
    seasons = item.get("seasons", [])

    print("\nID:", league.get("id"))
    print("Nome:", league.get("name"))
    print("País:", country.get("name"))
    print("Temporadas:", [s.get("year") for s in seasons])