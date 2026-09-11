import json
from pathlib import Path

import pandas as pd

from src.current.clients.football_data_client import FootballDataClient


class HistoricalStandingsService:
    def __init__(
        self,
        client: FootballDataClient,
        raw_dir: str | Path = "data/current/raw/standings",
        processed_dir: str | Path = "data/current/processed/standings",
    ):
        self.client = client
        self.raw_dir = Path(raw_dir)
        self.processed_dir = Path(processed_dir)

        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)

    def fetch_season(
        self,
        competition: str,
        season: int,
    ) -> dict:
        return self.client.get_standings(
            competition=competition,
            season=season,
        )

    @staticmethod
    def extract_total_table(data: dict) -> list[dict]:
        for standing in data["standings"]:
            if standing["type"] == "TOTAL":
                return standing["table"]

        raise ValueError("TOTAL standings table not found.")

    @staticmethod
    def build_dataframe(
        table: list[dict],
        season: int,
    ) -> pd.DataFrame:
        rows = []

        for entry in table:
            played = entry["playedGames"]

            rows.append(
                {
                    "season": season,
                    "position": entry["position"],
                    "team_id": entry["team"]["id"],
                    "team": entry["team"]["name"],
                    "played": played,
                    "points": entry["points"],
                    "goals_for": entry["goalsFor"],
                    "goals_against": entry["goalsAgainst"],
                    "goal_difference": entry["goalDifference"],
                    "ppg": entry["points"] / played if played else 0.0,
                    "gd_per_game": (
                        entry["goalDifference"] / played
                        if played
                        else 0.0
                    ),
                }
            )

        return pd.DataFrame(rows)

    def save_raw(
        self,
        data: dict,
        competition: str,
        season: int,
    ) -> Path:
        path = self.raw_dir / f"{competition}_{season}.json"

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=2,
            )

        return path

    def save_processed(
        self,
        dataframe: pd.DataFrame,
        competition: str,
        season: int,
    ) -> Path:
        path = self.processed_dir / f"{competition}_{season}.csv"

        dataframe.to_csv(
            path,
            index=False,
        )

        return path

    def collect_season(
        self,
        competition: str,
        season: int,
    ) -> pd.DataFrame:
        data = self.fetch_season(
            competition=competition,
            season=season,
        )

        self.save_raw(
            data=data,
            competition=competition,
            season=season,
        )

        table = self.extract_total_table(data)

        dataframe = self.build_dataframe(
            table=table,
            season=season,
        )

        self.save_processed(
            dataframe=dataframe,
            competition=competition,
            season=season,
        )

        return dataframe

    def collect_seasons(
        self,
        competition: str,
        seasons: list[int],
    ) -> pd.DataFrame:
        dataframes = []

        for season in seasons:
            dataframe = self.collect_season(
                competition=competition,
                season=season,
            )

            dataframes.append(dataframe)

        combined = pd.concat(
            dataframes,
            ignore_index=True,
        )

        path = (
            self.processed_dir
            / f"{competition}_historical_standings.csv"
        )

        combined.to_csv(
            path,
            index=False,
        )

        return combined



