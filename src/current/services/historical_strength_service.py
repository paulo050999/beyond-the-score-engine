import pandas as pd


class HistoricalStrengthService:

    SEASON_WEIGHTS = {
        2023: 0.20,
        2024: 0.30,
        2025: 0.50,
    }

    @classmethod
    def calculate_historical_strength(
        cls,
        dataset: pd.DataFrame,
    ) -> pd.DataFrame:
        result = dataset.copy()

        result["season_weight"] = (
            result["season"]
            .map(cls.SEASON_WEIGHTS)
        )

        if result["season_weight"].isna().any():
            unknown_seasons = (
                result.loc[
                    result["season_weight"].isna(),
                    "season",
                ]
                .unique()
                .tolist()
            )

            raise ValueError(
                "No weight configured for seasons: "
                f"{unknown_seasons}"
            )

        weighted_rows = []

        for team_id, group in result.groupby("team_id"):
            group = group.copy()

            available_weight = group[
                "season_weight"
            ].sum()

            group["normalized_season_weight"] = (
                group["season_weight"]
                / available_weight
            )

            group["weighted_strength"] = (
                group["season_strength"]
                * group["normalized_season_weight"]
            )

            historical_strength = group[
                "weighted_strength"
            ].sum()

            latest = group.sort_values(
                "season",
                ascending=False,
            ).iloc[0]

            weighted_rows.append(
                {
                    "team_id": team_id,
                    "team": latest["team"],
                    "seasons_available": len(group),
                    "historical_strength": (
                        historical_strength
                    ),
                }
            )

        return pd.DataFrame(weighted_rows)