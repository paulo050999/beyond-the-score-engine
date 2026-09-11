import pandas as pd


class PromotionStrengthCalibrationService:

    @staticmethod
    def add_transition_metrics(
        dataset: pd.DataFrame,
    ) -> pd.DataFrame:
        result = dataset.copy()

        result["ppg_delta"] = (
            result["pl_ppg"]
            - result["elc_ppg"]
        )

        result["gd_per_game_delta"] = (
            result["pl_gd_per_game"]
            - result["elc_gd_per_game"]
        )

        result["ppg_ratio"] = (
            result["pl_ppg"]
            / result["elc_ppg"]
        )

        return result

    @staticmethod
    def summarize_transition_metrics(
        dataset: pd.DataFrame,
    ) -> dict:
        return {
            "observations": len(dataset),
            "mean_ppg_delta": dataset["ppg_delta"].mean(),
            "median_ppg_delta": dataset["ppg_delta"].median(),
            "mean_gd_per_game_delta": (
                dataset["gd_per_game_delta"].mean()
            ),
            "median_gd_per_game_delta": (
                dataset["gd_per_game_delta"].median()
            ),
            "mean_ppg_ratio": dataset["ppg_ratio"].mean(),
            "median_ppg_ratio": dataset["ppg_ratio"].median(),
            "std_ppg_delta": dataset["ppg_delta"].std(),
            "std_gd_per_game_delta": (
                dataset["gd_per_game_delta"].std()
            ),
            "std_ppg_ratio": dataset["ppg_ratio"].std(),
            "min_ppg_ratio": dataset["ppg_ratio"].min(),
            "max_ppg_ratio": dataset["ppg_ratio"].max(),
        }

    @staticmethod
    def summarize_by_season(
        dataset: pd.DataFrame,
    ) -> pd.DataFrame:
        return (
            dataset
            .groupby(["elc_season", "pl_season"])
            .agg(
                observations=("team", "count"),
                mean_ppg_delta=("ppg_delta", "mean"),
                mean_ppg_ratio=("ppg_ratio", "mean"),
                mean_gd_per_game_delta=(
                    "gd_per_game_delta",
                    "mean",
                ),
            )
            .reset_index()
        )
    @staticmethod
    def summarize_promoted_pl_performance(
        dataset: pd.DataFrame,
    ) -> dict:
        return {
            "observations": len(dataset),
            "mean_pl_ppg": dataset["pl_ppg"].mean(),
            "median_pl_ppg": dataset["pl_ppg"].median(),
            "std_pl_ppg": dataset["pl_ppg"].std(),
            "mean_pl_gd_per_game": (
                dataset["pl_gd_per_game"].mean()
            ),
            "median_pl_gd_per_game": (
                dataset["pl_gd_per_game"].median()
            ),
            "std_pl_gd_per_game": (
                dataset["pl_gd_per_game"].std()
            ),
   }
    @staticmethod
    def summarize_by_promotion_route(
        dataset: pd.DataFrame,
    ) -> pd.DataFrame:
        result = dataset.copy()

        result["promotion_route"] = result[
            "elc_position"
        ].apply(
            lambda position: (
                "automatic"
                if position <= 2
                else "playoff"
            )
        )

        return (
            result
            .groupby("promotion_route")
            .agg(
                observations=("team", "count"),
                mean_pl_ppg=("pl_ppg", "mean"),
                median_pl_ppg=("pl_ppg", "median"),
                mean_pl_gd_per_game=(
                    "pl_gd_per_game",
                    "mean",
                ),
                median_pl_gd_per_game=(
                    "pl_gd_per_game",
                    "median",
                ),
            )
            .reset_index()
        )   
     