from typing import Any

from src.api.football_api import FootballAPI
from src.constants.statistics_mapping import (
    FLOAT_FIELDS,
    PERCENTAGE_FIELDS,
    STATISTIC_FIELDS,
)
from src.models.match_statistics import MatchStatistics


class StatisticsService:
    def __init__(self, api: FootballAPI | None = None):
        self.api = api or FootballAPI()

    def fetch_fixture_statistics(
        self,
        fixture_id: int,
    ) -> dict[int, MatchStatistics]:
        data = self.api.get_statistics(fixture_id)

        return self.normalize_fixture_statistics(data)

    def normalize_fixture_statistics(
        self,
        data: dict[str, Any],
    ) -> dict[int, MatchStatistics]:
        normalized_statistics: dict[int, MatchStatistics] = {}

        for team_data in data.get("response", []):
            team = team_data.get("team", {})
            team_id = team.get("id")

            if team_id is None:
                continue

            raw_statistics = team_data.get("statistics", [])

            normalized_statistics[team_id] = (
                self._normalize_team_statistics(raw_statistics)
            )

        return normalized_statistics

    def _normalize_team_statistics(
        self,
        raw_statistics: list[dict[str, Any]],
    ) -> MatchStatistics:
        normalized_values: dict[str, int | float | None] = {}

        for statistic in raw_statistics:
            api_field = statistic.get("type")
            raw_value = statistic.get("value")

            model_field = STATISTIC_FIELDS.get(api_field)

            if model_field is None:
                continue

            normalized_values[model_field] = self._normalize_value(
                field=model_field,
                value=raw_value,
            )

        return MatchStatistics(**normalized_values)

    def _normalize_value(
        self,
        field: str,
        value: Any,
    ) -> int | float | None:
        if value is None:
            return None

        if field in PERCENTAGE_FIELDS:
            return self._normalize_percentage(value)

        if field in FLOAT_FIELDS:
            return self._normalize_float(value)

        return self._normalize_integer(value)

    @staticmethod
    def _normalize_percentage(value: Any) -> float | None:
        try:
            if isinstance(value, str):
                value = value.replace("%", "").strip()

            return float(value)
        except (TypeError, ValueError):
            return None

    @staticmethod
    def _normalize_float(value: Any) -> float | None:
        try:
            return float(value)
        except (TypeError, ValueError):
            return None

    @staticmethod
    def _normalize_integer(value: Any) -> int | None:
        try:
            return int(value)
        except (TypeError, ValueError):
            return None