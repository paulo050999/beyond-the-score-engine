import pytest

from src.engines.indicator_engine import (
    IndicatorEngine,
    MissingRequiredStatisticError,
)
from src.knowledge_base.builder import KnowledgeBaseBuilder


def build_engine():
    registry = KnowledgeBaseBuilder().build(
        "src/knowledge"
    )

    return IndicatorEngine(registry)


def test_evaluate_chance_quality():
    engine = build_engine()

    result = engine.evaluate(
        indicator_id="chance_quality",
        match_statistics={
            "expected_goals": 2.0,
        },
        reference_values={
            "accumulated_goal_threat": [
                0.5,
                1.0,
                1.5,
                2.0,
                2.5,
            ],
        },
    )

    assert result.indicator_id == "chance_quality"
    assert result.score == pytest.approx(70.0)


def test_evaluation_tracks_evidence_score():
    engine = build_engine()

    result = engine.evaluate(
        indicator_id="chance_quality",
        match_statistics={
            "expected_goals": 2.0,
        },
        reference_values={
            "accumulated_goal_threat": [
                0.5,
                1.0,
                1.5,
                2.0,
                2.5,
            ],
        },
    )

    assert (
        result.evidence_scores[
            "accumulated_goal_threat"
        ]
        == pytest.approx(70.0)
    )


def test_evaluation_tracks_used_statistics():
    engine = build_engine()

    result = engine.evaluate(
        indicator_id="chance_quality",
        match_statistics={
            "expected_goals": 2.0,
        },
        reference_values={
            "accumulated_goal_threat": [
                0.5,
                1.0,
                1.5,
                2.0,
                2.5,
            ],
        },
    )

    assert result.used_statistics["expected_goals"] == 2.0


def test_missing_required_statistic_fails():
    engine = build_engine()

    with pytest.raises(
        MissingRequiredStatisticError,
        match="expected_goals",
    ):
        engine.evaluate(
            indicator_id="chance_quality",
            match_statistics={},
            reference_values={
                "accumulated_goal_threat": [
                    0.5,
                    1.0,
                    1.5,
                ],
            },
        )
def test_evaluate_offensive_volume():
    engine = build_engine()

    result = engine.evaluate(
        indicator_id="offensive_volume",
        match_statistics={
            "total_shots": 18,
            "shots_on_target": 7,
        },
        reference_values={
            "shot_volume": [
                6,
                8,
                10,
                12,
                14,
                18,
                20,
            ],
            "shot_accuracy_pressure": [
                1,
                2,
                3,
                4,
                5,
                7,
                8,
            ],
        },
    )

    assert result.indicator_id == "offensive_volume"

    assert (
        result.evidence_scores["shot_volume"]
        == pytest.approx(78.5714285714)
    )

    assert (
        result.evidence_scores["shot_accuracy_pressure"]
        == pytest.approx(78.5714285714)
    )

    assert result.score == pytest.approx(
        78.5714285714
    )