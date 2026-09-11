from pathlib import Path

from dotenv import load_dotenv

from src.current.clients.football_data_client import FootballDataClient


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

client = FootballDataClient()

data = client.get_competition_teams(
    competition="PL",
    season=2026,
)

print("Quantidade:", data["count"])
print()

for team in data["teams"]:
    print(
        team["id"],
        "-",
        team["name"],
    )