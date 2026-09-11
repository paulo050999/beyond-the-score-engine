from io import StringIO

import pandas as pd
import requests


class HistoricalPlFallbackClient:
    BASE_URL = (
        "https://raw.githubusercontent.com/"
        "datasets/football-datasets/"
        "main/datasets/premier-league"
    )

    @staticmethod
    def _season_code(season: int) -> str:
        next_year = (season + 1) % 100

        return (
            f"{season % 100:02d}"
            f"{next_year:02d}"
        )

    def get_matches(
        self,
        season: int,
    ) -> pd.DataFrame:
        season_code = self._season_code(
            season
        )

        url = (
            f"{self.BASE_URL}/"
            f"season-{season_code}.csv"
        )

        response = requests.get(
            url,
            timeout=30,
        )

        response.raise_for_status()

        return pd.read_csv(
            StringIO(response.text)
        )