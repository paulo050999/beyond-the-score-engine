from typing import Any


TeamStats = dict[str, int | float]
Fixture = dict[str, Any]
TeamStatsCollection = dict[str, TeamStats]


def initialize_team_stats() -> TeamStats:
    """Create the initial statistics structure for a team."""
    return {
        "games": 0,
        "wins": 0,
        "draws": 0,
        "losses": 0,
        "goals_for": 0,
        "goals_against": 0,
        "goal_difference": 0,
        "points": 0,
        "clean_sheets": 0,
        "failed_to_score": 0,
    }


def register_match_result(
    stats: TeamStats,
    goals_for: int,
    goals_against: int,
) -> None:
    """Register the result of one match for a team."""
    if goals_for > goals_against:
        stats["wins"] += 1
        stats["points"] += 3
    elif goals_for == goals_against:
        stats["draws"] += 1
        stats["points"] += 1
    else:
        stats["losses"] += 1


def register_match_events(
    stats: TeamStats,
    goals_for: int,
    goals_against: int,
) -> None:
    """Register match events such as clean sheets and failed scoring."""
    if goals_against == 0:
        stats["clean_sheets"] += 1

    if goals_for == 0:
        stats["failed_to_score"] += 1


def update_team_stats(
    stats: TeamStats,
    goals_for: int,
    goals_against: int,
) -> None:
    """Update a team's accumulated statistics after one match."""
    stats["games"] += 1
    stats["goals_for"] += goals_for
    stats["goals_against"] += goals_against

    register_match_result(stats, goals_for, goals_against)
    register_match_events(stats, goals_for, goals_against)


def ensure_team_exists(
    team_stats: TeamStatsCollection,
    team_name: str,
) -> None:
    """Initialize a team in the statistics collection when necessary."""
    if team_name not in team_stats:
        team_stats[team_name] = initialize_team_stats()


def calculate_rate(value: int | float, total: int) -> float:
    """Calculate a rate safely, avoiding division by zero."""
    if total == 0:
        return 0.0

    return round(value / total, 3)


def calculate_derived_metrics(stats: TeamStats) -> None:
    """Add derived performance metrics to a team's statistics."""
    games = int(stats["games"])

    stats["goal_difference"] = (
        stats["goals_for"] - stats["goals_against"]
    )
    stats["goals_per_game"] = calculate_rate(stats["goals_for"], games)
    stats["goals_against_per_game"] = calculate_rate(
        stats["goals_against"],
        games,
    )
    stats["win_rate"] = calculate_rate(stats["wins"], games)
    stats["draw_rate"] = calculate_rate(stats["draws"], games)
    stats["loss_rate"] = calculate_rate(stats["losses"], games)
    stats["points_per_game"] = calculate_rate(stats["points"], games)


def calculate_team_stats(
    fixtures: list[Fixture],
) -> TeamStatsCollection:
    """Calculate accumulated and derived statistics for all teams."""
    team_stats: TeamStatsCollection = {}

    for fixture in fixtures:
        home_team = fixture["home_team"]
        away_team = fixture["away_team"]
        home_goals = fixture["home_goals"]
        away_goals = fixture["away_goals"]

        ensure_team_exists(team_stats, home_team)
        ensure_team_exists(team_stats, away_team)

        update_team_stats(
            team_stats[home_team],
            home_goals,
            away_goals,
        )
        update_team_stats(
            team_stats[away_team],
            away_goals,
            home_goals,
        )

    for stats in team_stats.values():
        calculate_derived_metrics(stats)

    return team_stats