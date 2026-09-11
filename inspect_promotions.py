from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

from src.current.clients.football_data_client import (
    FootballDataClient,
)
from src.current.services.initial_strength_dataset_service import (
    InitialStrengthDatasetService,
)


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

client = FootballDataClient()
service = InitialStrengthDatasetService()


pl = pd.read_csv(
    "data/current/processed/standings/"
    "PL_historical_standings.csv"
)

elc = pd.read_csv(
    "data/current/processed/standings/"
    "ELC_historical_standings.csv"
)


def pl_season_teams(season: int) -> pd.DataFrame:
    return pl[
        pl["season"] == season
    ][["team_id", "team"]].copy()


# Championship 2023/24 -> PL 2024/25
promoted_2024 = service.detect_promotions(
    championship=elc,
    premier_league_next_season=pl_season_teams(2024),
    championship_season=2023,
)


# Championship 2024/25 -> PL 2025/26
promoted_2025 = service.detect_promotions(
    championship=elc,
    premier_league_next_season=pl_season_teams(2025),
    championship_season=2024,
)


# Championship 2025/26 -> PL 2026/27
current_data = client.get_competition_teams(
    competition="PL",
    season=2026,
)

pl_2026 = pd.DataFrame(
    [
        {
            "team_id": team["id"],
            "team": team["name"],
        }
        for team in current_data["teams"]
    ]
)

promoted_2026 = service.detect_promotions(
    championship=elc,
    premier_league_next_season=pl_2026,
    championship_season=2025,
)


for season, promoted in [
    ("2023/24 -> 2024/25", promoted_2024),
    ("2024/25 -> 2025/26", promoted_2025),
    ("2025/26 -> 2026/27", promoted_2026),
]:
    print()
    print(season)

    print(
        promoted[
            [
                "position",
                "team",
                "ppg",
                "gd_per_game",
            ]
        ].to_string(index=False)
    )