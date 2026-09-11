from unittest.mock import Mock, patch

from src.current.clients.football_data_uk_client import (
    FootballDataUkClient,
)


def test_season_code():
    assert FootballDataUkClient._season_code(2022) == "2223"
    assert FootballDataUkClient._season_code(2015) == "1516"


@patch(
    "src.current.clients.football_data_uk_client.requests.get"
)
def test_get_matches_calls_correct_url(mock_get):
    mock_response = Mock()

    mock_response.text = (
        "HomeTeam,AwayTeam,FTHG,FTAG,FTR\n"
        "Team A,Team B,2,1,H\n"
    )

    mock_response.raise_for_status.return_value = None

    mock_get.return_value = mock_response

    client = FootballDataUkClient()

    dataframe = client.get_matches(
        competition_code="E1",
        season=2022,
    )

    mock_get.assert_called_once_with(
        "https://www.football-data.co.uk/"
        "mmz4281/2223/E1.csv",
        timeout=30,
    )

    assert len(dataframe) == 1
    assert dataframe.iloc[0]["HomeTeam"] == "Team A"