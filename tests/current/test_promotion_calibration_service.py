import pandas as pd

from src.current.services.promotion_calibration_service import (
    PromotionCalibrationService,
)


def test_build_transition_dataset_detects_promoted_teams():
    championship = pd.DataFrame(
        [
            {
                "season": 2022,
                "position": 1,
                "team": "Burnley",
                "ppg": 2.19,
                "gd_per_game": 1.13,
            },
            {
                "season": 2022,
                "position": 2,
                "team": "Sheffield United",
                "ppg": 1.98,
                "gd_per_game": 0.74,
            },
            {
                "season": 2022,
                "position": 3,
                "team": "Team Not Promoted",
                "ppg": 1.80,
                "gd_per_game": 0.50,
            },
            {
                "season": 2022,
                "position": 5,
                "team": "Luton",
                "ppg": 1.74,
                "gd_per_game": 0.39,
            },
        ]
    )

    premier_league = pd.DataFrame(
        [
            {
                "season": 2023,
                "position": 19,
                "team": "Burnley FC",
                "ppg": 0.63,
                "gd_per_game": -0.97,
            },
            {
                "season": 2023,
                "position": 20,
                "team": "Sheffield United FC",
                "ppg": 0.42,
                "gd_per_game": -1.82,
            },
            {
                "season": 2023,
                "position": 18,
                "team": "Luton Town FC",
                "ppg": 0.68,
                "gd_per_game": -0.87,
            },
        ]
    )

    result = (
        PromotionCalibrationService
        .build_transition_dataset(
            championship=championship,
            premier_league=premier_league,
            championship_season=2022,
        )
    )

    assert len(result) == 3

    assert set(result["canonical_team"]) == {
        "burnley",
        "sheffield united",
        "luton town",
    }

    assert "team not promoted" not in set(
        result["canonical_team"]

    )

def test_build_calibration_dataset_combines_transitions():
    championship_tables = {
        2021: pd.DataFrame(
            [
                {
                    "season": 2021,
                    "position": 1,
                    "team": "Team A",
                    "ppg": 2.0,
                    "gd_per_game": 1.0,
                }
            ]
        ),
        2022: pd.DataFrame(
            [
                {
                    "season": 2022,
                    "position": 2,
                    "team": "Team B",
                    "ppg": 1.9,
                    "gd_per_game": 0.8,
                }
            ]
        ),
    }

    premier_league_tables = {
        2022: pd.DataFrame(
            [
                {
                    "season": 2022,
                    "position": 15,
                    "team": "Team A",
                    "ppg": 1.1,
                    "gd_per_game": -0.3,
                }
            ]
        ),
        2023: pd.DataFrame(
            [
                {
                    "season": 2023,
                    "position": 17,
                    "team": "Team B",
                    "ppg": 0.9,
                    "gd_per_game": -0.6,
                }
            ]
        ),
    }

    result = (
        PromotionCalibrationService
        .build_calibration_dataset(
            championship_tables=championship_tables,
            premier_league_tables=premier_league_tables,
        )
    )

    assert len(result) == 2

    assert set(result["canonical_team"]) == {
        "team a",
        "team b",
    }

    assert set(result["elc_season"]) == {
        2021,
        2022,
    }

    assert set(result["pl_season"]) == {
        2022,
        2023,
    }