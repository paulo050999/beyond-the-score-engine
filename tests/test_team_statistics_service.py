from services.team_statistics_service import calculate_team_stats


def test_calculate_team_stats():
    fixtures = [
        {
            "home_team": "Brazil",
            "away_team": "Argentina",
            "home_goals": 2,
            "away_goals": 0,
        },
        {
            "home_team": "Brazil",
            "away_team": "France",
            "home_goals": 1,
            "away_goals": 1,
        },
        {
            "home_team": "Argentina",
            "away_team": "France",
            "home_goals": 0,
            "away_goals": 3,
        },
    ]

    result = calculate_team_stats(fixtures)

    brazil = result["Brazil"]
    argentina = result["Argentina"]
    france = result["France"]

    assert brazil["games"] == 2
    assert brazil["wins"] == 1
    assert brazil["draws"] == 1
    assert brazil["losses"] == 0
    assert brazil["goals_for"] == 3
    assert brazil["goals_against"] == 1
    assert brazil["goal_difference"] == 2
    assert brazil["points"] == 4
    assert brazil["clean_sheets"] == 1
    assert brazil["failed_to_score"] == 0
    assert brazil["goals_per_game"] == 1.5
    assert brazil["goals_against_per_game"] == 0.5
    assert brazil["win_rate"] == 0.5
    assert brazil["draw_rate"] == 0.5
    assert brazil["loss_rate"] == 0.0
    assert brazil["points_per_game"] == 2.0

    assert argentina["games"] == 2
    assert argentina["wins"] == 0
    assert argentina["losses"] == 2
    assert argentina["goals_for"] == 0
    assert argentina["goals_against"] == 5
    assert argentina["goal_difference"] == -5
    assert argentina["points"] == 0
    assert argentina["clean_sheets"] == 0
    assert argentina["failed_to_score"] == 2
    assert argentina["loss_rate"] == 1.0

    assert france["games"] == 2
    assert france["wins"] == 1
    assert france["draws"] == 1
    assert france["losses"] == 0
    assert france["points"] == 4