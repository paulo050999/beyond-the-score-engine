from pathlib import Path

from dotenv import load_dotenv

from src.current.clients.football_data_client import (
    FootballDataClient,
)
from src.current.services.historical_standings_service import (
    HistoricalStandingsService,
)


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

client = FootballDataClient()

service = HistoricalStandingsService(
    client=client,
)

df = service.collect_seasons(
    competition="ELC",
    seasons=[
        2025,
        2024,
        2023,
    ],
)

print(df)

print()
print("Total de registros:", len(df))

print()
print("Temporadas:")
print(df.groupby("season").size())

print()
print("Top 6 por temporada:")

for season in sorted(df["season"].unique()):
    print(f"\nChampionship {season}/{str(season + 1)[-2:]}")

    table = (
        df[df["season"] == season]
        .sort_values("position")
        .head(6)
    )

    print(
        table[
            [
                "position",
                "team",
                "played",
                "points",
                "ppg",
                "gd_per_game",
            ]
        ].to_string(index=False)
    )