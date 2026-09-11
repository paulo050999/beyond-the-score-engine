from pathlib import Path

import pandas as pd


class InitialStrengthDatasetService:
    def __init__(
        self,
        historical_path: str | Path = (
            "data/current/processed/standings/"
            "PL_historical_standings.csv"
        ),
    ):
        self.historical_path = Path(historical_path)

    def load_historical(self) -> pd.DataFrame:
        if not self.historical_path.exists():
            raise FileNotFoundError(
                f"Historical standings file not found: "
                f"{self.historical_path}"
            )

        return pd.read_csv(self.historical_path)

    @staticmethod
    def build_team_history(
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:
        team_history = (
            dataframe.groupby("team")
            .agg(
                seasons_available=("season", "nunique"),
                first_season=("season", "min"),
                last_season=("season", "max"),
            )
            .reset_index()
        )

        return team_history.sort_values(
            by=[
                "seasons_available",
                "team",
            ],
            ascending=[
                False,
                True,
            ],
        ).reset_index(drop=True)

    @staticmethod
    def build_current_team_profiles(
        historical: pd.DataFrame,
        current_teams: list[dict],
        latest_historical_season: int,
    ) -> pd.DataFrame:
        history_summary = (
            historical.groupby(
                ["team_id", "team"]
            )
            .agg(
                seasons_available=("season", "nunique"),
                first_season=("season", "min"),
                last_season=("season", "max"),
            )
            .reset_index()
        )

        latest_team_ids = set(
            historical.loc[
                historical["season"] == latest_historical_season,
                "team_id",
            ]
        )

        rows = []

        for team in current_teams:
            team_id = team["id"]
            team_name = team["name"]

            history = history_summary[
                history_summary["team_id"] == team_id
            ]

            if history.empty:
                seasons_available = 0
                first_season = None
                last_season = None
            else:
                record = history.iloc[0]

                seasons_available = int(
                    record["seasons_available"]
                )
                first_season = int(record["first_season"])
                last_season = int(record["last_season"])

            promoted = team_id not in latest_team_ids

            rows.append(
                {
                    "team_id": team_id,
                    "team": team_name,
                    "status": (
                        "promoted"
                        if promoted
                        else "returning"
                    ),
                    "seasons_available": seasons_available,
                    "first_season": first_season,
                    "last_season": last_season,
                }
            )

        return pd.DataFrame(rows)

    @staticmethod
    def detect_promotions(
        championship: pd.DataFrame,
        premier_league_next_season: pd.DataFrame,
        championship_season: int,
    ) -> pd.DataFrame:
        championship_season_data = championship[
            championship["season"] == championship_season
        ].copy()

        championship_team_ids = set(
            championship_season_data["team_id"]
        )

        promoted = premier_league_next_season[
            premier_league_next_season["team_id"].isin(
                championship_team_ids
            )
        ].copy()

        result = championship_season_data[
            championship_season_data["team_id"].isin(
                promoted["team_id"]
            )
        ].copy()

        return (
            result[
                [
                    "season",
                    "position",
                    "team_id",
                    "team",
                    "played",
                    "points",
                    "ppg",
                    "gd_per_game",
                ]
            ]
            .sort_values("position")
            .reset_index(drop=True)
        )