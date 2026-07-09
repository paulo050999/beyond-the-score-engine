def initialize_team_stats():
    return {
        "games": 0,
        "wins": 0,
        "draws": 0,
        "losses": 0,
        "goals_for": 0,
        "goals_against": 0,
        "goal_difference": 0,
        "points": 0,
    }


def update_team_stats(stats, goals_for, goals_against):
    stats["games"] += 1
    stats["goals_for"] += goals_for
    stats["goals_against"] += goals_against
    stats["goal_difference"] = stats["goals_for"] - stats["goals_against"]

    if goals_for > goals_against:
        stats["wins"] += 1
        stats["points"] += 3
    elif goals_for == goals_against:
        stats["draws"] += 1
        stats["points"] += 1
    else:
        stats["losses"] += 1


def calculate_team_stats(fixtures):
    team_stats = {}

    for fixture in fixtures:
        home_team = fixture["home_team"]
        away_team = fixture["away_team"]
        home_goals = fixture["home_goals"]
        away_goals = fixture["away_goals"]

        if home_team not in team_stats:
            team_stats[home_team] = initialize_team_stats()

        if away_team not in team_stats:
            team_stats[away_team] = initialize_team_stats()

        update_team_stats(team_stats[home_team], home_goals, away_goals)
        update_team_stats(team_stats[away_team], away_goals, home_goals)

    return team_stats