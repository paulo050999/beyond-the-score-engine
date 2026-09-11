import pandas as pd

from src.current.services.historical_strength_service import (
    HistoricalStrengthService,
)
from src.current.services.initial_strength_dataset_service import (
    InitialStrengthDatasetService,
)
from src.current.services.initial_strength_service import (
    InitialStrengthService,
)
from src.current.services.season_strength_service import (
    SeasonStrengthService,
)


class InitialStrengthPipelineService:

    @classmethod
    def build(
        cls,
        historical: pd.DataFrame,
        current_teams: list[dict],
        latest_historical_season: int,
    ) -> pd.DataFrame:
        season_strength_frames = []

        for season in sorted(
            historical["season"].unique()
        ):
            season_data = historical[
                historical["season"] == season
            ].copy()

            season_with_strength = (
                SeasonStrengthService
                .calculate_season_strength(
                    season_data
                )
            )

            season_strength_frames.append(
                season_with_strength
            )

        historical_with_strength = pd.concat(
            season_strength_frames,
            ignore_index=True,
        )

        historical_strength = (
            HistoricalStrengthService
            .calculate_historical_strength(
                historical_with_strength
            )
        )

        profiles = (
            InitialStrengthDatasetService
            .build_current_team_profiles(
                historical=historical,
                current_teams=current_teams,
                latest_historical_season=(
                    latest_historical_season
                ),
            )
        )

        profiles = profiles.merge(
            historical_strength[
                [
                    "team_id",
                    "historical_strength",
                ]
            ],
            on="team_id",
            how="left",
        )

        result = (
            InitialStrengthService
            .calculate_initial_strength(
                profiles
            )
        )

        result = result.sort_values(
            by=[
                "initial_strength",
                "team",
            ],
            ascending=[
                False,
                True,
            ],
        ).reset_index(
            drop=True
        )

        result.insert(
            0,
            "initial_rank",
            result["initial_strength"]
            .rank(
                method="min",
                ascending=False,
            )
            .astype(int),
        )

        return result