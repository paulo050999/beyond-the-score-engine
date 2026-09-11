import pandas as pd
import pytest

from src.current.services.promotion_strength_calibration_service import (
    PromotionStrengthCalibrationService,
)


@pytest.fixture
def sample_dataset():
    return pd.DataFrame(
        {
            "team": ["Team A", "Team B", "Team C"],
            "elc_ppg": [2.0, 1.8, 1.5],
            "elc_gd_per_game": [1.0, 0.6, 0.3],
            "pl_ppg": [1.2, 0.9, 0.6],
            "pl_gd_per_game": [-0.2, -0.5, -0.8],
        }
    )


def test_add_transition_metrics(sample_dataset):
    result = (
        PromotionStrengthCalibrationService
        .add_transition_metrics(sample_dataset)
    )

    assert "ppg_delta" in result.columns
    assert "gd_per_game_delta" in result.columns
    assert "ppg_ratio" in result.columns

    assert result.loc[0, "ppg_delta"] == pytest.approx(-0.8)
    assert result.loc[0, "gd_per_game_delta"] == pytest.approx(-1.2)
    assert result.loc[0, "ppg_ratio"] == pytest.approx(0.6)


def test_summarize_transition_metrics(sample_dataset):
    enriched = (
        PromotionStrengthCalibrationService
        .add_transition_metrics(sample_dataset)
    )

    summary = (
        PromotionStrengthCalibrationService
        .summarize_transition_metrics(enriched)
    )

    assert summary["observations"] == 3
    assert summary["mean_ppg_delta"] == pytest.approx(
        -0.8666667
    )
    assert summary["mean_ppg_ratio"] == pytest.approx(
        (0.6 + 0.5 + 0.4) / 3
    )


def test_original_dataset_is_not_modified(sample_dataset):
    original_columns = list(sample_dataset.columns)

    PromotionStrengthCalibrationService.add_transition_metrics(
        sample_dataset
    )

    assert list(sample_dataset.columns) == original_columns

def test_summarize_by_season():
    dataset = pd.DataFrame(
        {
            "team": [
                "Team A",
                "Team B",
                "Team C",
                "Team D",
            ],
            "elc_season": [2020, 2020, 2021, 2021],
            "pl_season": [2021, 2021, 2022, 2022],
            "ppg_delta": [-1.0, -0.8, -0.6, -0.4],
            "ppg_ratio": [0.4, 0.5, 0.6, 0.7],
            "gd_per_game_delta": [
                -1.5,
                -1.3,
                -1.0,
                -0.8,
            ],
        }
    )

    result = (
        PromotionStrengthCalibrationService
        .summarize_by_season(dataset)
    )

    assert len(result) == 2

    first_season = result.iloc[0]

    assert first_season["observations"] == 2
    assert first_season["mean_ppg_delta"] == pytest.approx(-0.9)
    assert first_season["mean_ppg_ratio"] == pytest.approx(0.45)

    assert first_season[
        "mean_gd_per_game_delta"
    ] == pytest.approx(-1.4)

@staticmethod
def summarize_promoted_pl_performance(
    dataset: pd.DataFrame,
) -> dict:
    return {
        "observations": len(dataset),
        "mean_pl_ppg": dataset["pl_ppg"].mean(),
        "median_pl_ppg": dataset["pl_ppg"].median(),
        "std_pl_ppg": dataset["pl_ppg"].std(),
        "mean_pl_gd_per_game": (
            dataset["pl_gd_per_game"].mean()
        ),
        "median_pl_gd_per_game": (
            dataset["pl_gd_per_game"].median()
        ),
        "std_pl_gd_per_game": (
            dataset["pl_gd_per_game"].std()
        ),
    }
def test_summarize_by_promotion_route():
    dataset = pd.DataFrame(
        {
            "team": [
                "Team A",
                "Team B",
                "Team C",
                "Team D",
            ],
            "elc_position": [1, 2, 3, 5],
            "pl_ppg": [1.2, 1.0, 0.8, 0.6],
            "pl_gd_per_game": [
                -0.2,
                -0.4,
                -0.8,
                -1.0,
            ],
        }
    )

    result = (
        PromotionStrengthCalibrationService
        .summarize_by_promotion_route(dataset)
    )

    automatic = result[
        result["promotion_route"] == "automatic"
    ].iloc[0]

    playoff = result[
        result["promotion_route"] == "playoff"
    ].iloc[0]

    assert automatic["observations"] == 2
    assert playoff["observations"] == 2

    assert automatic["mean_pl_ppg"] == pytest.approx(
        1.1
    )

    assert playoff["mean_pl_ppg"] == pytest.approx(
        0.7
    )

def test_summarize_promoted_pl_performance():
    dataset = pd.DataFrame(
        {
            "pl_ppg": [0.6, 0.9, 1.2],
            "pl_gd_per_game": [-1.0, -0.5, 0.0],
        }
    )

    result = (
        PromotionStrengthCalibrationService
        .summarize_promoted_pl_performance(dataset)
    )

    assert result["observations"] == 3
    assert result["mean_pl_ppg"] == pytest.approx(0.9)
    assert result["median_pl_ppg"] == pytest.approx(0.9)
    assert result["mean_pl_gd_per_game"] == pytest.approx(-0.5)
