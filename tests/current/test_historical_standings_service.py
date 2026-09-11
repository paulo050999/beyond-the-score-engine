import pytest
import pandas as pd

from src.current.services.historical_standings_service import (
    HistoricalStandingsService,
)


def sample_api_response():
    return {
        "standings": [
            {
                "type": "TOTAL",
                "table": [
                    {
                        "position": 1,
                        "team": {
                            "id": 10,
                            "name": "Test FC",
                        },
                        "playedGames": 10,
                        "points": 25,
                        "goalsFor": 20,
                        "goalsAgainst": 10,
                        "goalDifference": 10,
                    }
                ],
            }
        ]
    }


def test_extract_total_table():
    data = sample_api_response()

    table = HistoricalStandingsService.extract_total_table(data)

    assert len(table) == 1
    assert table[0]["team"]["name"] == "Test FC"


def test_build_dataframe_calculates_ppg():
    data = sample_api_response()
    table = HistoricalStandingsService.extract_total_table(data)

    df = HistoricalStandingsService.build_dataframe(
        table=table,
        season=2025,
    )

    assert df.iloc[0]["ppg"] == pytest.approx(2.5)


def test_build_dataframe_calculates_gd_per_game():
    data = sample_api_response()
    table = HistoricalStandingsService.extract_total_table(data)

    df = HistoricalStandingsService.build_dataframe(
        table=table,
        season=2025,
    )

    assert df.iloc[0]["gd_per_game"] == pytest.approx(1.0)


def test_extract_total_table_raises_error_when_missing():
    data = {
        "standings": [
            {
                "type": "HOME",
                "table": [],
            }
        ]
    }

    with pytest.raises(
        ValueError,
        match="TOTAL standings table not found",
    ):
        HistoricalStandingsService.extract_total_table(data)

def test_collect_seasons_combines_multiple_seasons(
    monkeypatch,
    tmp_path,
):
    service = HistoricalStandingsService(
        client=None,
        processed_dir=tmp_path,
    )

    season_2025 = pd.DataFrame(
        [{"season": 2025, "team": "Team A"}]
    )

    season_2024 = pd.DataFrame(
        [{"season": 2024, "team": "Team B"}]
    )

    def fake_collect_season(competition, season):
        if season == 2025:
            return season_2025

        return season_2024

    monkeypatch.setattr(
        service,
        "collect_season",
        fake_collect_season,
    )

    df = service.collect_seasons(
        competition="PL",
        seasons=[2025, 2024],
    )

    assert len(df) == 2
    assert set(df["season"]) == {2024, 2025}

    output_file = (
        tmp_path / "PL_historical_standings.csv"
    )

    assert output_file.exists()