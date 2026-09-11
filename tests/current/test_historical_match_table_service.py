import pandas as pd
import pytest

from src.current.services.historical_match_table_service import (
    HistoricalMatchTableService,
)


def sample_matches():
    return pd.DataFrame(
        [
            {
                "HomeTeam": "Team A",
                "AwayTeam": "Team B",
                "FTHG": 2,
                "FTAG": 0,
            },
            {
                "HomeTeam": "Team B",
                "AwayTeam": "Team A",
                "FTHG": 1,
                "FTAG": 1,
            },
        ]
    )


def test_build_table_calculates_points():
    table = HistoricalMatchTableService.build_table(
        sample_matches(),
        season=2022,
    )

    team_a = table[
        table["team"] == "Team A"
    ].iloc[0]

    team_b = table[
        table["team"] == "Team B"
    ].iloc[0]

    assert team_a["points"] == 4
    assert team_b["points"] == 1


def test_build_table_calculates_goal_statistics():
    table = HistoricalMatchTableService.build_table(
        sample_matches(),
        season=2022,
    )

    team_a = table[
        table["team"] == "Team A"
    ].iloc[0]

    assert team_a["played"] == 2
    assert team_a["goals_for"] == 3
    assert team_a["goals_against"] == 1
    assert team_a["goal_difference"] == 2

    assert team_a["ppg"] == pytest.approx(2.0)
    assert team_a["gd_per_game"] == pytest.approx(1.0)


def test_build_table_orders_teams():
    table = HistoricalMatchTableService.build_table(
        sample_matches(),
        season=2022,
    )

    assert table.iloc[0]["team"] == "Team A"
    assert table.iloc[0]["position"] == 1

    assert table.iloc[1]["team"] == "Team B"
    assert table.iloc[1]["position"] == 2


def test_build_table_rejects_missing_columns():
    matches = pd.DataFrame(
        [
            {
                "HomeTeam": "Team A",
                "AwayTeam": "Team B",
            }
        ]
    )

    with pytest.raises(
        ValueError,
        match="Missing required columns",
    ):
        HistoricalMatchTableService.build_table(
            matches,
            season=2022,
        )