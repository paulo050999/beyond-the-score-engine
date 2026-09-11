from pathlib import Path
import pandas as pd


from dotenv import load_dotenv

from src.current.clients.football_data_client import (
    FootballDataClient,
)
from src.current.services.initial_strength_dataset_service import (
    InitialStrengthDatasetService,
)
from src.current.services.season_strength_service import (
    SeasonStrengthService,
)
from src.current.services.historical_strength_service import (
    HistoricalStrengthService,
)


env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)


client = FootballDataClient()

dataset_service = InitialStrengthDatasetService()
season_strength_service = SeasonStrengthService()
historical_strength_service = HistoricalStrengthService()


# ==========================================================
# 1. HISTÓRICO PL
# ==========================================================

historical = dataset_service.load_historical()


# ==========================================================
# 2. SEASON STRENGTH DAS TEMPORADAS HISTÓRICAS
# ==========================================================

season_strength_frames = []

for season in sorted(historical["season"].unique()):
    season_data = historical[
        historical["season"] == season
    ].copy()

    season_with_strength = (
        season_strength_service.calculate_season_strength(
            season_data
        )
    )

    season_strength_frames.append(
        season_with_strength
    )

historical_with_strength = pd.concat(
    season_strength_frames,
    ignore_index=True,
)


# ==========================================================
# 3. HISTORICAL STRENGTH
# ==========================================================

historical_strength = (
    historical_strength_service.calculate_historical_strength(
        historical_with_strength
    )
)


# ==========================================================
# 4. CLUBES ATUAIS DA PREMIER LEAGUE 2026/27
# ==========================================================

current_data = client.get_competition_teams(
    competition="PL",
    season=2026,
)

profiles = dataset_service.build_current_team_profiles(
    historical=historical,
    current_teams=current_data["teams"],
    latest_historical_season=2025,
)


# ==========================================================
# 5. JUNTA PERFIL ATUAL + HISTORICAL STRENGTH
# ==========================================================

profiles_with_strength = profiles.merge(
    historical_strength[
        [
            "team_id",
            "historical_strength",
        ]
    ],
    on="team_id",
    how="left",
)


# ==========================================================
# 6. INSPEÇÃO
# ==========================================================

profiles_with_strength = profiles_with_strength.sort_values(
    by=[
        "status",
        "historical_strength",
        "team",
    ],
    ascending=[
        True,
        False,
        True,
    ],
).reset_index(drop=True)


print()
print("=" * 100)
print("CURRENT PREMIER LEAGUE 2026/27 — HISTORICAL STRENGTH PROFILES")
print("=" * 100)

print(
    profiles_with_strength.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}",
    )
)


print()
print("=" * 100)
print("STATUS")
print("=" * 100)

print(
    profiles_with_strength[
        "status"
    ].value_counts()
)


print()
print("=" * 100)
print("TEMPORADAS DISPONÍVEIS")
print("=" * 100)

print(
    profiles_with_strength[
        "seasons_available"
    ]
    .value_counts()
    .sort_index(ascending=False)
)


print()
print("=" * 100)
print("PROMOVIDOS")
print("=" * 100)

promoted = profiles_with_strength[
    profiles_with_strength["status"] == "promoted"
]

print(
    promoted.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}",
    )
)


print()
print("=" * 100)
print("CLUBES ATUAIS COM HISTÓRICO PARCIAL")
print("=" * 100)

partial_history = profiles_with_strength[
    profiles_with_strength["seasons_available"] < 3
]

print(
    partial_history.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}",
    )
)