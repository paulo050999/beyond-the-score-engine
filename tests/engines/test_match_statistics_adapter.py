from dataclasses import dataclass

from src.engines.match_statistics_adapter import (
    MatchStatisticsAdapter,
)


@dataclass
class FakeMatchStatistics:
    expected_goals: float


def test_adapter_exposes_expected_goals():
    match_statistics = FakeMatchStatistics(
        expected_goals=2.1,
    )

    adapter = MatchStatisticsAdapter()

    result = adapter.to_indicator_input(
        match_statistics
    )

    assert result == {
        "expected_goals": 2.1,
    }