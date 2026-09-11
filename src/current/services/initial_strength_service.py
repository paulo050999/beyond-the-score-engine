import pandas as pd

from src.current.services.promoted_strength_service import (
    PromotedStrengthService,
)


class InitialStrengthService:

    @classmethod
    def calculate_initial_strength(
        cls,
        profiles: pd.DataFrame,
    ) -> pd.DataFrame:
        result = profiles.copy()

        result["initial_strength"] = (
            result["historical_strength"]
        )

        promoted_mask = (
            result["status"] == "promoted"
        )

        result.loc[
            promoted_mask,
            "initial_strength",
        ] = (
            PromotedStrengthService
            .get_promoted_strength()
        )

        return result