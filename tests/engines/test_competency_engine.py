import pytest

from src.engines.competency_engine import (
    CompetencyEngine,
    MissingIndicatorScoreError,
)
from src.knowledge_base.builder import KnowledgeBaseBuilder


def build_engine():
    registry = KnowledgeBaseBuilder().build(
        "src/knowledge"
    )

    return CompetencyEngine(registry)


def test_evaluate_creation():
    engine = build_engine()

    result = engine.evaluate(
        competency_id="creation",
        indicator_scores={
            "chance_quality": 70.0,
            "offensive_volume": 80.0,
        },
    )

    assert result.competency_id == "creation"
    assert result.score == pytest.approx(75.0)

    assert result.indicator_scores == {
        "chance_quality": 70.0,
        "offensive_volume": 80.0,
    }


def test_evaluate_finishing():
    engine = build_engine()

    result = engine.evaluate(
        competency_id="finishing",
        indicator_scores={
            "shot_selection": 70.0,
        },
    )

    assert result.competency_id == "finishing"
    assert result.score == pytest.approx(70.0)


def test_missing_indicator_score_fails():
    engine = build_engine()

    with pytest.raises(
        MissingIndicatorScoreError,
        match="offensive_volume",
    ):
        engine.evaluate(
            competency_id="creation",
            indicator_scores={
                "chance_quality": 70.0,
            },
        )