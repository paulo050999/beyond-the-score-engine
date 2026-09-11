from pathlib import Path

from dotenv import load_dotenv

from src.current.clients.football_data_client import FootballDataClient
from src.current.services.historical_standings_service import (
    HistoricalStandingsService,
)


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

client = FootballDataClient()
service = HistoricalStandingsService(client)

df = service.collect_seasons(
    competition="PL",
    seasons=[2025, 2024, 2023],
)

print(df)

print()
print("Total de registros:", len(df))
print("Temporadas:", sorted(df["season"].unique()))

print()
print(df.groupby("season").size())


for season in sorted(df["season"].unique()):
    teams = (
        df[df["season"] == season]
        .sort_values("position")
        ["team"]
        .tolist()
    )

    print(f"\nPremier League {season}/{str(season + 1)[-2:]}")

    for team in teams:
        print(f"- {team}")