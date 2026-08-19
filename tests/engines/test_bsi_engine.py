import pytest

from src.engines.bsi_engine import (
    MissingCompetencyScoreError,
    OffensiveBSIEngine,
)


def test_evaluate_offensive_bsi():
    engine = OffensiveBSIEngine()

    result = engine.evaluate(
        competency_scores={
            "creation": 74.2857142857,
            "finishing": 70.0,
        }
    )

    assert result.score == pytest.approx(
        72.14285714285
    )

    assert result.competency_scores == {
        "creation": 74.2857142857,
        "finishing": 70.0,
    }


def test_missing_competency_score_fails():
    engine = OffensiveBSIEngine()

    with pytest.raises(
        MissingCompetencyScoreError,
        match="finishing",
    ):
        engine.evaluate(
            competency_scores={
                "creation": 74.2857142857,
            }
        )