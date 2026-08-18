from dataclasses import fields
from typing import Any
from src.constants.statistics_mapping import STATISTIC_FIELDS
from src.api.football_api import FootballAPI
from src.models.match_statistics import MatchStatistics
from src.services.statistics_service import StatisticsService


class APICoverageAudit:
    def __init__(
        self,
        api: FootballAPI | None = None,
        statistics_service: StatisticsService | None = None,
    ):
        self.api = api or FootballAPI()
        self.statistics_service = (
            statistics_service or StatisticsService(api=self.api)
        )

    def audit_competition(
        self,
        league_id: int,
        season: int,
        sample_size: int = 5,
    ) -> dict[str, Any]:
        fixtures_data = self.api.get_fixtures(
            league_id=league_id,
            season=season,
        )

        fixtures = fixtures_data.get("response", [])

        finished_fixtures = [
            fixture
            for fixture in fixtures
            if fixture.get("fixture", {})
            .get("status", {})
            .get("short") == "FT"
        ]

        selected_fixtures = finished_fixtures[-sample_size:]

        field_names = [
            field.name
            for field in fields(MatchStatistics)
        ]

        available_counts = {
            field_name: 0
            for field_name in field_names
        }

        fixture_results = []

        for fixture in selected_fixtures:
            fixture_info = fixture.get("fixture", {})
            teams = fixture.get("teams", {})

            fixture_id = fixture_info.get("id")

            if fixture_id is None:
                continue

            raw_statistics = self.api.get_statistics(fixture_id)

            statistics_by_team = (
                self.statistics_service.normalize_fixture_statistics(
                    raw_statistics
                )
            )

            fixture_coverage = self._calculate_fixture_coverage(
                raw_statistics
            )

            for field_name, is_available in fixture_coverage.items():
                if is_available:
                    available_counts[field_name] += 1

            fixture_results.append(
                {
                    "fixture_id": fixture_id,
                    "date": fixture_info.get("date"),
                    "home_team": teams.get("home", {}).get("name"),
                    "away_team": teams.get("away", {}).get("name"),
                    "coverage": fixture_coverage,
                }
            )

        audited_fixtures = len(fixture_results)

        coverage_summary = {}

        for field_name, available in available_counts.items():
            coverage_percentage = (
                round((available / audited_fixtures) * 100, 2)
                if audited_fixtures
                else 0.0
            )

            coverage_summary[field_name] = {
                "available": available,
                "total": audited_fixtures,
                "coverage": coverage_percentage,
            }

        return {
            "league_id": league_id,
            "season": season,
            "requested_sample_size": sample_size,
            "audited_fixtures": audited_fixtures,
            "coverage": coverage_summary,
            "fixtures": fixture_results,
        }

    @staticmethod
    def _calculate_fixture_coverage(
        raw_statistics: dict[str, Any],
    ) -> dict[str, bool]:
        field_names = [
            field.name
            for field in fields(MatchStatistics)
        ]

        coverage = {
            field_name: False
            for field_name in field_names
        }

        for team_data in raw_statistics.get("response", []):
            for statistic in team_data.get("statistics", []):
                api_field = statistic.get("type")
                model_field = STATISTIC_FIELDS.get(api_field)

                if model_field is not None:
                    coverage[model_field] = True

        return coverage