import os
import requests
import pandas as pd
from dotenv import load_dotenv
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
pd.set_option("display.max_colwidth", 50)


load_dotenv()

API_KEY = os.getenv("API_FOOTBALL_KEY")
BASE_URL = "https://v3.football.api-sports.io"

# Na API-Football, você pode confirmar o ID da Copa pesquisando por "World Cup"
# usando o endpoint /leagues. Em muitos exemplos, competições mantêm ID fixo.
WORLD_CUP_LEAGUE_ID = 1
SEASON = 2022


def api_get(endpoint: str, params: dict) -> dict:
    headers = {
        "x-apisports-key": API_KEY
    }

    response = requests.get(
        f"{BASE_URL}{endpoint}",
        headers=headers,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    return response.json()


def get_world_cup_fixtures() -> list:
    data = api_get(
        "/fixtures",
        {
            "league": WORLD_CUP_LEAGUE_ID,
            "season": SEASON
        }
    )

    return data.get("response", [])


def format_fixtures(fixtures: list) -> pd.DataFrame:
    rows = []

    for item in fixtures:
        fixture = item.get("fixture", {})
        league = item.get("league", {})
        teams = item.get("teams", {})
        goals = item.get("goals", {})
        score = item.get("score", {})

        rows.append({
            "data": fixture.get("date"),
            "fase": league.get("round"),
            "status": fixture.get("status", {}).get("long"),
            "mandante": teams.get("home", {}).get("name"),
            "visitante": teams.get("away", {}).get("name"),
            "gols_mandante": goals.get("home"),
            "gols_visitante": goals.get("away"),
            "penaltis_mandante": score.get("penalty", {}).get("home"),
            "penaltis_visitante": score.get("penalty", {}).get("away"),
            "estadio": fixture.get("venue", {}).get("name"),
            "cidade": fixture.get("venue", {}).get("city"),
        })

    return pd.DataFrame(rows)


def main():
    fixtures = get_world_cup_fixtures()
    df = format_fixtures(fixtures)

    print(df.head(20).to_string(index=False))

    df.to_csv(
        "world_cup_2022_fixtures.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nArquivo salvo: world_cup_2022_fixtures.csv")


if __name__ == "__main__":
    main()