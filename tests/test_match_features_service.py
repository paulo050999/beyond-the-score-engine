from services.match_features_service import (
    generate_match_features,
)


def test_generate_match_features_creates_two_records_per_fixture():
    fixtures = [
        {
            "home_team": "Brazil",
            "away_team": "Argentina",
            "home_goals": 2,
            "away_goals": 0,
            "competition": "World Cup",
            "date": "2022-12-18",
        }
    ]

    result = generate_match_features(fixtures)

    assert len(result) == 2


def test_generate_home_team_record():
    fixtures = [
        {
            "home_team": "Brazil",
            "away_team": "Argentina",
            "home_goals": 2,
            "away_goals": 0,
            "competition": "World Cup",
            "date": "2022-12-18",
        }
    ]

    result = generate_match_features(fixtures)

    brazil = result[0]

    assert brazil["team"] == "Brazil"
    assert brazil["opponent"] == "Argentina"
    assert brazil["venue"] == "home"
    assert brazil["goals_for"] == 2
    assert brazil["goals_against"] == 0
    assert brazil["goal_difference"] == 2
    assert brazil["result"] == "win"
    assert brazil["points"] == 3


def test_generate_away_team_record():
    fixtures = [
        {
            "home_team": "Brazil",
            "away_team": "Argentina",
            "home_goals": 2,
            "away_goals": 0,
        }
    ]

    result = generate_match_features(fixtures)

    argentina = result[1]

    assert argentina["team"] == "Argentina"
    assert argentina["opponent"] == "Brazil"
    assert argentina["venue"] == "away"
    assert argentina["goals_for"] == 0
    assert argentina["goals_against"] == 2
    assert argentina["goal_difference"] == -2
    assert argentina["result"] == "loss"
    assert argentina["points"] == 0