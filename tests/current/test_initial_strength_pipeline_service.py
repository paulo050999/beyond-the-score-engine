import pandas as pd

from src.current.services.initial_strength_pipeline_service import (
    InitialStrengthPipelineService,
)


def test_builds_initial_strength_ranking():
    historical = pd.DataFrame(
        [
            {
                "season": 2025,
                "team_id": 1,
                "team": "Strong FC",
                "ppg": 2.0,
                "gd_per_game": 1.0,
            },
            {
                "season": 2025,
                "team_id": 2,
                "team": "Weak FC",
                "ppg": 1.0,
                "gd_per_game": -1.0,
            },
        ]
    )

    current_teams = [
        {
            "id": 1,
            "name": "Strong FC",
        },
        {
            "id": 2,
            "name": "Weak FC",
        },
        {
            "id": 3,
            "name": "Promoted FC",
        },
    ]

    result = (
        InitialStrengthPipelineService
        .build(
            historical=historical,
            current_teams=current_teams,
            latest_historical_season=2025,
        )
    )

    assert len(result) == 3

    assert (
        result.loc[
            result["team"] == "Strong FC",
            "initial_strength",
        ].iloc[0]
        == 1.0
    )

    assert (
        result.loc[
            result["team"] == "Weak FC",
            "initial_strength",
        ].iloc[0]
        == 0.0
    )

    assert (
        result.loc[
            result["team"] == "Promoted FC",
            "initial_strength",
        ].iloc[0]
        == 0.1537
    )


def test_promoted_clubs_share_same_rank():
    historical = pd.DataFrame(
        [
            {
                "season": 2025,
                "team_id": 1,
                "team": "Returning FC",
                "ppg": 2.0,
                "gd_per_game": 1.0,
            }
        ]
    )

    current_teams = [
        {
            "id": 1,
            "name": "Returning FC",
        },
        {
            "id": 2,
            "name": "Promoted A FC",
        },
        {
            "id": 3,
            "name": "Promoted B FC",
        },
    ]

    result = (
        InitialStrengthPipelineService
        .build(
            historical=historical,
            current_teams=current_teams,
            latest_historical_season=2025,
        )
    )

    promoted = result[
        result["status"] == "promoted"
    ]

    assert (
        promoted["initial_strength"]
        == 0.1537
    ).all()

    assert (
        promoted["initial_rank"].nunique()
        == 1
    )