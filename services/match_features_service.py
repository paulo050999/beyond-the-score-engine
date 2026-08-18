from typing import Any


Fixture = dict[str, Any]
MatchFeature = dict[str, Any]


def determine_result(
    goals_for: int,
    goals_against: int,
) -> str:
    """Return the match result from the team's perspective."""
    if goals_for > goals_against:
        return "win"

    if goals_for == goals_against:
        return "draw"

    return "loss"


def calculate_match_points(
    goals_for: int,
    goals_against: int,
) -> int:
    """Return the points earned by a team in one match."""
    if goals_for > goals_against:
        return 3

    if goals_for == goals_against:
        return 1

    return 0


def build_team_match_record(
    *,
    team: str,
    opponent: str,
    goals_for: int,
    goals_against: int,
    venue: str,
    fixture: Fixture,
) -> MatchFeature:
    """Create one match-level record from a team's perspective."""
    return {
        "team": team,
        "opponent": opponent,
        "competition": fixture.get("competition"),
        "date": fixture.get("date"),
        "venue": venue,
        "goals_for": goals_for,
        "goals_against": goals_against,
        "goal_difference": goals_for - goals_against,
        "result": determine_result(
            goals_for,
            goals_against,
        ),
        "points": calculate_match_points(
            goals_for,
            goals_against,
        ),
    }


def generate_match_features(
    fixtures: list[Fixture],
) -> list[MatchFeature]:
    """
    Transform fixtures into team-perspective match records.

    Each fixture generates two records:
    one for the home team and another for the away team.
    """
    match_features: list[MatchFeature] = []

    for fixture in fixtures:
        home_team = fixture["home_team"]
        away_team = fixture["away_team"]
        home_goals = fixture["home_goals"]
        away_goals = fixture["away_goals"]

        home_record = build_team_match_record(
            team=home_team,
            opponent=away_team,
            goals_for=home_goals,
            goals_against=away_goals,
            venue="home",
            fixture=fixture,
        )

        away_record = build_team_match_record(
            team=away_team,
            opponent=home_team,
            goals_for=away_goals,
            goals_against=home_goals,
            venue="away",
            fixture=fixture,
        )

        match_features.extend(
            [home_record, away_record]
        )

    return match_features