import pandas as pd

from src.current.services.initial_strength_service import (
    InitialStrengthService,
)


def test_returning_club_uses_historical_strength():
    profiles = pd.DataFrame(
        [
            {
                "team_id": 57,
                "team": "Arsenal FC",
                "status": "returning",
                "historical_strength": 0.9576,
            }
        ]
    )

    result = (
        InitialStrengthService
        .calculate_initial_strength(
            profiles
        )
    )

    assert (
        result.loc[
            0,
            "initial_strength",
        ]
        == 0.9576
    )


def test_promoted_club_uses_promoted_baseline():
    profiles = pd.DataFrame(
        [
            {
                "team_id": 1076,
                "team": "Coventry City FC",
                "status": "promoted",
                "historical_strength": None,
            }
        ]
    )

    result = (
        InitialStrengthService
        .calculate_initial_strength(
            profiles
        )
    )

    assert (
        result.loc[
            0,
            "initial_strength",
        ]
        == 0.1537
    )


def test_promoted_club_with_history_still_uses_baseline():
    profiles = pd.DataFrame(
        [
            {
                "team_id": 349,
                "team": "Ipswich Town FC",
                "status": "promoted",
                "historical_strength": 0.1375,
            }
        ]
    )

    result = (
        InitialStrengthService
        .calculate_initial_strength(
            profiles
        )
    )

    assert (
        result.loc[
            0,
            "initial_strength",
        ]
        == 0.1537
    )


def test_original_dataframe_is_not_modified():
    profiles = pd.DataFrame(
        [
            {
                "team_id": 57,
                "team": "Arsenal FC",
                "status": "returning",
                "historical_strength": 0.9576,
            }
        ]
    )

    InitialStrengthService.calculate_initial_strength(
        profiles
    )

    assert "initial_strength" not in profiles.columns