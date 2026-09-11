import pandas as pd


class HistoricalMatchTableService:
    REQUIRED_COLUMNS = {
        "HomeTeam",
        "AwayTeam",
        "FTHG",
        "FTAG",
    }

    @classmethod
    def build_table(
        cls,
        matches: pd.DataFrame,
        season: int,
    ) -> pd.DataFrame:
        missing_columns = (
            cls.REQUIRED_COLUMNS - set(matches.columns)
        )

        if missing_columns:
            raise ValueError(
                f"Missing required columns: "
                f"{sorted(missing_columns)}"
            )

        teams = sorted(
            set(matches["HomeTeam"])
            | set(matches["AwayTeam"])
        )

        records = {
            team: {
                "season": season,
                "team": team,
                "played": 0,
                "points": 0,
                "goals_for": 0,
                "goals_against": 0,
            }
            for team in teams
        }

        for _, match in matches.iterrows():
            home = match["HomeTeam"]
            away = match["AwayTeam"]

            home_goals = int(match["FTHG"])
            away_goals = int(match["FTAG"])

            records[home]["played"] += 1
            records[away]["played"] += 1

            records[home]["goals_for"] += home_goals
            records[home]["goals_against"] += away_goals

            records[away]["goals_for"] += away_goals
            records[away]["goals_against"] += home_goals

            if home_goals > away_goals:
                records[home]["points"] += 3

            elif away_goals > home_goals:
                records[away]["points"] += 3

            else:
                records[home]["points"] += 1
                records[away]["points"] += 1

        dataframe = pd.DataFrame(
            records.values()
        )

        dataframe["goal_difference"] = (
            dataframe["goals_for"]
            - dataframe["goals_against"]
        )

        dataframe["ppg"] = (
            dataframe["points"]
            / dataframe["played"]
        )

        dataframe["gd_per_game"] = (
            dataframe["goal_difference"]
            / dataframe["played"]
        )

        dataframe = dataframe.sort_values(
            by=[
                "points",
                "goal_difference",
                "goals_for",
            ],
            ascending=[
                False,
                False,
                False,
            ],
        ).reset_index(drop=True)

        dataframe.insert(
            1,
            "position",
            range(1, len(dataframe) + 1),
        )

        return dataframe