from unittest.mock import Mock, patch

from src.current.clients.football_data_client import FootballDataClient


@patch("src.current.clients.football_data_client.requests.get")
def test_get_standings_calls_correct_endpoint(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"standings": []}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    client = FootballDataClient(api_key="test-token")

    result = client.get_standings(
        competition="PL",
        season=2025,
    )

    mock_get.assert_called_once_with(
        "https://api.football-data.org/v4/competitions/PL/standings",
        headers={"X-Auth-Token": "test-token"},
        params={"season": 2025},
        timeout=30,
    )

    assert result == {"standings": []}


def test_client_requires_api_key(monkeypatch):
    monkeypatch.delenv("FOOTBALL_DATA_API_KEY", raising=False)

    try:
        FootballDataClient()
        assert False, "Expected ValueError"
    except ValueError as error:
        assert "FOOTBALL_DATA_API_KEY" in str(error)

@patch("src.current.clients.football_data_client.requests.get")
def test_get_competition_teams_calls_correct_endpoint(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "count": 20,
        "teams": [],
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    client = FootballDataClient(api_key="test-token")

    result = client.get_competition_teams(
        competition="PL",
        season=2026,
    )

    mock_get.assert_called_once_with(
        "https://api.football-data.org/v4/competitions/PL/teams",
        headers={"X-Auth-Token": "test-token"},
        params={"season": 2026},
        timeout=30,
    )

    assert result == {
        "count": 20,
        "teams": [],
    }