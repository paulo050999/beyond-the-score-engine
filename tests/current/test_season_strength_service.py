import pandas as pd
import pytest

from src.current.services.season_strength_service import (
    SeasonStrengthService,
)


def test_normalize_metric():
    series = pd.Series([1.0, 2.0, 3.0])

    result = SeasonStrengthService.normalize_metric(series)

    assert result.iloc[0] == pytest.approx(0.0)
    assert result.iloc[1] == pytest.approx(0.5)
    assert result.iloc[2] == pytest.approx(1.0)


def test_normalize_metric_when_all_values_are_equal():
    series = pd.Series([2.0, 2.0, 2.0])

    result = SeasonStrengthService.normalize_metric(series)

    assert result.iloc[0] == pytest.approx(0.5)
    assert result.iloc[1] == pytest.approx(0.5)
    assert result.iloc[2] == pytest.approx(0.5)


def test_calculate_season_strength():
    dataset = pd.DataFrame(
        {
            "team": ["A", "B", "C"],
            "ppg": [1.0, 2.0, 3.0],
            "gd_per_game": [-1.0, 0.0, 1.0],
        }
    )

    result = (
        SeasonStrengthService
        .calculate_season_strength(dataset)
    )

    assert "normalized_ppg" in result.columns
    assert "normalized_gd_per_game" in result.columns
    assert "season_strength" in result.columns

    assert result.loc[0, "season_strength"] == pytest.approx(0.0)
    assert result.loc[1, "season_strength"] == pytest.approx(0.5)
    assert result.loc[2, "season_strength"] == pytest.approx(1.0)


def test_season_strength_uses_75_25_weights():
    dataset = pd.DataFrame(
        {
            "team": ["A", "B", "C"],
            "ppg": [1.0, 3.0, 2.0],
            "gd_per_game": [-1.0, 0.0, 1.0],
        }
    )

    result = (
        SeasonStrengthService
        .calculate_season_strength(dataset)
    )

    team_b = result[
        result["team"] == "B"
    ].iloc[0]

    expected = (
        0.75 * 1.0
        + 0.25 * 0.5
    )

    assert team_b["season_strength"] == pytest.approx(
        expected
    )


def test_original_dataset_is_not_modified():
    dataset = pd.DataFrame(
        {
            "team": ["A", "B"],
            "ppg": [1.0, 2.0],
            "gd_per_game": [-0.5, 0.5],
        }
    )

    original_columns = list(dataset.columns)

    SeasonStrengthService.calculate_season_strength(
        dataset
    )

    assert list(dataset.columns) == original_columns