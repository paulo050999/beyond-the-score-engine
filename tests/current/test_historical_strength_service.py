import pandas as pd
import pytest

from src.current.services.historical_strength_service import (
    HistoricalStrengthService,
)


def test_calculate_three_season_historical_strength():
    dataset = pd.DataFrame(
        {
            "team_id": [1, 1, 1],
            "team": ["Team A", "Team A", "Team A"],
            "season": [2023, 2024, 2025],
            "season_strength": [0.4, 0.6, 0.8],
        }
    )

    result = (
        HistoricalStrengthService
        .calculate_historical_strength(dataset)
    )

    team = result.iloc[0]

    expected = (
        0.20 * 0.4
        + 0.30 * 0.6
        + 0.50 * 0.8
    )

    assert team["historical_strength"] == pytest.approx(
        expected
    )

    assert team["seasons_available"] == 3


def test_weights_are_renormalized_when_season_is_missing():
    dataset = pd.DataFrame(
        {
            "team_id": [1, 1],
            "team": ["Team A", "Team A"],
            "season": [2024, 2025],
            "season_strength": [0.4, 0.8],
        }
    )

    result = (
        HistoricalStrengthService
        .calculate_historical_strength(dataset)
    )

    expected = (
        (0.30 / 0.80) * 0.4
        + (0.50 / 0.80) * 0.8
    )

    assert result.iloc[0][
        "historical_strength"
    ] == pytest.approx(expected)


def test_single_available_season_receives_full_weight():
    dataset = pd.DataFrame(
        {
            "team_id": [1],
            "team": ["Team A"],
            "season": [2025],
            "season_strength": [0.72],
        }
    )

    result = (
        HistoricalStrengthService
        .calculate_historical_strength(dataset)
    )

    assert result.iloc[0][
        "historical_strength"
    ] == pytest.approx(0.72)


def test_multiple_teams_are_calculated_independently():
    dataset = pd.DataFrame(
        {
            "team_id": [1, 1, 2, 2],
            "team": [
                "Team A",
                "Team A",
                "Team B",
                "Team B",
            ],
            "season": [
                2024,
                2025,
                2024,
                2025,
            ],
            "season_strength": [
                0.4,
                0.8,
                0.7,
                0.5,
            ],
        }
    )

    result = (
        HistoricalStrengthService
        .calculate_historical_strength(dataset)
    )

    assert len(result) == 2


def test_unknown_season_raises_error():
    dataset = pd.DataFrame(
        {
            "team_id": [1],
            "team": ["Team A"],
            "season": [2022],
            "season_strength": [0.5],
        }
    )

    with pytest.raises(
        ValueError,
        match="No weight configured",
    ):
        (
            HistoricalStrengthService
            .calculate_historical_strength(dataset)
        )