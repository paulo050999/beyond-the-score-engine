import pandas as pd


class SeasonStrengthService:

    PPG_WEIGHT = 0.75
    GD_PER_GAME_WEIGHT = 0.25

    @staticmethod
    def normalize_metric(
        series: pd.Series,
    ) -> pd.Series:
        minimum = series.min()
        maximum = series.max()

        if maximum == minimum:
            return pd.Series(
                0.5,
                index=series.index,
                dtype=float,
            )

        return (
            series - minimum
        ) / (
            maximum - minimum
        )

    @classmethod
    def calculate_season_strength(
        cls,
        dataset: pd.DataFrame,
    ) -> pd.DataFrame:
        result = dataset.copy()

        result["normalized_ppg"] = (
            cls.normalize_metric(
                result["ppg"]
            )
        )

        result["normalized_gd_per_game"] = (
            cls.normalize_metric(
                result["gd_per_game"]
            )
        )

        result["season_strength"] = (
            cls.PPG_WEIGHT
            * result["normalized_ppg"]
            + cls.GD_PER_GAME_WEIGHT
            * result["normalized_gd_per_game"]
        )

        return result