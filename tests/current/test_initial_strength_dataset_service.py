import pandas as pd

from src.current.services.initial_strength_dataset_service import (
    InitialStrengthDatasetService,
)


def test_build_team_history_counts_available_seasons():
    dataframe = pd.DataFrame(
        [
            {
                "season": 2023,
                "team": "Team A",
            },
            {
                "season": 2024,
                "team": "Team A",
            },
            {
                "season": 2025,
                "team": "Team A",
            },
            {
                "season": 2024,
                "team": "Team B",
            },
            {
                "season": 2025,
                "team": "Team B",
            },
            {
                "season": 2025,
                "team": "Team C",
            },
        ]
    )

    result = (
        InitialStrengthDatasetService
        .build_team_history(dataframe)
    )

    team_a = result[result["team"] == "Team A"].iloc[0]
    team_b = result[result["team"] == "Team B"].iloc[0]
    team_c = result[result["team"] == "Team C"].iloc[0]

    assert team_a["seasons_available"] == 3
    assert team_b["seasons_available"] == 2
    assert team_c["seasons_available"] == 1

def test_build_current_team_profiles_identifies_promoted_clubs():
    historical = pd.DataFrame(
        [
            {
                "season": 2023,
                "team_id": 1,
                "team": "Team A",
            },
            {
                "season": 2024,
                "team_id": 1,
                "team": "Team A",
            },
            {
                "season": 2025,
                "team_id": 1,
                "team": "Team A",
            },
            {
                "season": 2024,
                "team_id": 2,
                "team": "Team B",
            },
        ]
    )

    current_teams = [
        {
            "id": 1,
            "name": "Team A",
        },
        {
            "id": 2,
            "name": "Team B",
        },
        {
            "id": 3,
            "name": "Team C",
        },
    ]

    result = (
        InitialStrengthDatasetService
        .build_current_team_profiles(
            historical=historical,
            current_teams=current_teams,
            latest_historical_season=2025,
        )
    )

    team_a = result[
        result["team_id"] == 1
    ].iloc[0]

    team_b = result[
        result["team_id"] == 2
    ].iloc[0]

    team_c = result[
        result["team_id"] == 3
    ].iloc[0]

    assert team_a["status"] == "returning"
    assert team_a["seasons_available"] == 3

    assert team_b["status"] == "promoted"
    assert team_b["seasons_available"] == 1

    assert team_c["status"] == "promoted"
    assert team_c["seasons_available"] == 0

def test_detect_promotions_uses_next_season_membership():
    championship = pd.DataFrame(
        [
            {
                "season": 2024,
                "position": 1,
                "team_id": 1,
                "team": "Team A",
                "played": 46,
                "points": 100,
                "ppg": 2.17,
                "gd_per_game": 1.10,
            },
            {
                "season": 2024,
                "position": 2,
                "team_id": 2,
                "team": "Team B",
                "played": 46,
                "points": 90,
                "ppg": 1.95,
                "gd_per_game": 0.80,
            },
            {
                "season": 2024,
                "position": 5,
                "team_id": 3,
                "team": "Team C",
                "played": 46,
                "points": 75,
                "ppg": 1.63,
                "gd_per_game": 0.30,
            },
            {
                "season": 2024,
                "position": 6,
                "team_id": 4,
                "team": "Team D",
                "played": 46,
                "points": 73,
                "ppg": 1.59,
                "gd_per_game": 0.20,
            },
        ]
    )

    premier_league_next_season = pd.DataFrame(
        [
            {
                "team_id": 1,
                "team": "Team A",
            },
            {
                "team_id": 2,
                "team": "Team B",
            },
            {
                "team_id": 4,
                "team": "Team D",
            },
        ]
    )

    result = InitialStrengthDatasetService.detect_promotions(
        championship=championship,
        premier_league_next_season=premier_league_next_season,
        championship_season=2024,
    )

    assert len(result) == 3

    assert set(result["team_id"]) == {
        1,
        2,
        4,
    }

    assert 3 not in set(result["team_id"])