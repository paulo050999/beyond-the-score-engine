from pathlib import Path

from dotenv import load_dotenv

from src.current.clients.football_data_client import FootballDataClient
from src.current.services.historical_standings_service import (
    HistoricalStandingsService,
)


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

client = FootballDataClient()

service = HistoricalStandingsService(
    client=client,
)

calibration_seasons = list(range(2023, 2026))

print("Coletando Championship...")

elc = service.collect_seasons(
    competition="ELC",
    seasons=calibration_seasons,
)

print("Coletando Premier League...")

pl = service.collect_seasons(
    competition="PL",
    seasons=calibration_seasons,
)

print()
print("Championship:")
print(elc.groupby("season").size())

print()
print("Premier League:")
print(pl.groupby("season").size())