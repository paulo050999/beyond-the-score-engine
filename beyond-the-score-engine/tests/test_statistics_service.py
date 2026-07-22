from src.models.match_statistics import MatchStatistics
from src.services.statistics_service import StatisticsService


class FakeFootballAPI:
    def get_statistics(self, fixture_id):
        return {
            "response": [
                {
                    "team": {
                        "id": 65,
                        "name": "Nottingham Forest",
                    },
                    "statistics": [
                        {"type": "Shots on Goal", "value": 2},
                        {"type": "Shots off Goal", "value": 4},
                        {"type": "Total Shots", "value": 10},
                        {"type": "Blocked Shots", "value": 4},
                        {"type": "Fouls", "value": 10},
                        {"type": "Corner Kicks", "value": 7},
                        {"type": "Offsides", "value": 5},
                        {"type": "Ball Possession", "value": "52%"},
                        {"type": "Yellow Cards", "value": 2},
                        {"type": "Red Cards", "value": None},
                        {"type": "Goalkeeper Saves", "value": 1},
                        {"type": "Total passes", "value": 420},
                        {"type": "Passes accurate", "value": 352},
                        {"type": "Passes %", "value": "84%"},
                        {"type": "expected_goals", "value": "1.20"},
                    ],
                },
                {
                    "team": {
                        "id": 49,
                        "name": "Chelsea",
                    },
                    "statistics": [
                        {"type": "Shots on Goal", "value": 2},
                        {"type": "Total Shots", "value": 6},
                        {"type": "Ball Possession", "value": "48%"},
                        {"type": "Total passes", "value": 409},
                        {"type": "Passes accurate", "value": 327},
                        {"type": "Passes %", "value": "80%"},
                        {"type": "expected_goals", "value": "1.09"},
                    ],
                },
            ]
        }


def test_fetch_fixture_statistics_returns_statistics_by_team():
    service = StatisticsService(api=FakeFootballAPI())

    result = service.fetch_fixture_statistics(fixture_id=1208399)

    assert set(result.keys()) == {65, 49}
    assert isinstance(result[65], MatchStatistics)
    assert isinstance(result[49], MatchStatistics)


def test_normalizes_integer_statistics():
    service = StatisticsService(api=FakeFootballAPI())

    result = service.fetch_fixture_statistics(fixture_id=1208399)
    forest = result[65]

    assert forest.shots == 10
    assert forest.shots_on_target == 2
    assert forest.blocked_shots == 4
    assert forest.corners == 7
    assert forest.passes == 420
    assert forest.accurate_passes == 352


def test_normalizes_percentage_statistics():
    service = StatisticsService(api=FakeFootballAPI())

    result = service.fetch_fixture_statistics(fixture_id=1208399)
    forest = result[65]

    assert forest.possession == 52.0
    assert forest.pass_accuracy == 84.0


def test_normalizes_expected_goals_as_float():
    service = StatisticsService(api=FakeFootballAPI())

    result = service.fetch_fixture_statistics(fixture_id=1208399)

    assert result[65].expected_goals == 1.20
    assert result[49].expected_goals == 1.09


def test_keeps_missing_statistics_as_none():
    service = StatisticsService(api=FakeFootballAPI())

    result = service.fetch_fixture_statistics(fixture_id=1208399)
    chelsea = result[49]

    assert chelsea.shots_off_target is None
    assert chelsea.red_cards is None
    assert chelsea.goalkeeper_saves is None


def test_ignores_unknown_statistics():
    service = StatisticsService(api=FakeFootballAPI())

    data = {
        "response": [
            {
                "team": {"id": 1},
                "statistics": [
                    {"type": "Unknown Statistic", "value": 999},
                    {"type": "Total Shots", "value": 12},
                ],
            }
        ]
    }

    result = service.normalize_fixture_statistics(data)

    assert result[1].shots == 12
    assert not hasattr(result[1], "unknown_statistic")


def test_returns_empty_dictionary_when_response_is_empty():
    service = StatisticsService(api=FakeFootballAPI())

    result = service.normalize_fixture_statistics({"response": []})

    assert result == {}