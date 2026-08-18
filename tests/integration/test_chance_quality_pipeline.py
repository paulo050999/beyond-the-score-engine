from dataclasses import dataclass

from src.engines.indicator_engine import IndicatorEngine
from src.engines.match_statistics_adapter import (
    MatchStatisticsAdapter,
)
from src.knowledge_base.builder import KnowledgeBaseBuilder


@dataclass
class FakeMatchStatistics:
    expected_goals: float


def test_match_statistics_to_chance_quality_pipeline():
    registry = KnowledgeBaseBuilder().build(
        "src/knowledge"
    )

    engine = IndicatorEngine(registry)
    adapter = MatchStatisticsAdapter()

    match_statistics = FakeMatchStatistics(
        expected_goals=2.0,
    )

    indicator_input = adapter.to_indicator_input(
        match_statistics
    )

    result = engine.evaluate(
        indicator_id="chance_quality",
        match_statistics=indicator_input,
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
    assert result.score == 70.0