from src.api.football_api import FootballAPI


api = FootballAPI()

data = api.search_leagues("World Cup")

for item in data.get("response", []):
    league = item.get("league", {})
    country = item.get("country", {})
    seasons = item.get("seasons", [])

    print("\nID:", league.get("id"))
    print("Nome:", league.get("name"))
    print("País:", country.get("name"))
    print("Temporadas:", [s.get("year") for s in seasons])
