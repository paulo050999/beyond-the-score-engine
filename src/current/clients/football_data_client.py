import os

import requests


class FootballDataClient:
    BASE_URL = "https://api.football-data.org/v4"

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("FOOTBALL_DATA_API_KEY")

        if not self.api_key:
            raise ValueError(
                "FOOTBALL_DATA_API_KEY is required to use FootballDataClient."
            )

    def _get(self, endpoint: str, params: dict | None = None) -> dict:
        url = f"{self.BASE_URL}/{endpoint.lstrip('/')}"

        response = requests.get(
            url,
            headers={"X-Auth-Token": self.api_key},
            params=params,
            timeout=30,
        )

        response.raise_for_status()

        return response.json()

    def get_standings(
        self,
        competition: str,
        season: int,
    ) -> dict:
        return self._get(
            f"competitions/{competition}/standings",
            params={"season": season},
        )

    def get_competition_teams(
        self,
        competition: str,
        season: int,
    ) -> dict:
        return self._get(
            f"competitions/{competition}/teams",
            params={"season": season},
        )