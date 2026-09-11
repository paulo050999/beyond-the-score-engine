import pandas as pd

from src.current.services.team_identity_service import (
    TeamIdentityService,
)


class PromotionCalibrationService:
    @staticmethod
    def build_transition_dataset(
        championship: pd.DataFrame,
        premier_league: pd.DataFrame,
        championship_season: int,
    ) -> pd.DataFrame:
        elc = championship[
            championship["season"] == championship_season
        ].copy()

        pl = premier_league[
            premier_league["season"] == championship_season + 1
        ].copy()

        elc["canonical_team"] = (
            elc["team"]
            .apply(TeamIdentityService.normalize)
        )

        pl["canonical_team"] = (
            pl["team"]
            .apply(TeamIdentityService.normalize)
        )

        promoted = elc.merge(
            pl,
            on="canonical_team",
            suffixes=("_elc", "_pl"),
        )

        result = pd.DataFrame(
            {
                "team": promoted["team_elc"],
                "canonical_team": promoted["canonical_team"],
                "elc_season": promoted["season_elc"],
                "pl_season": promoted["season_pl"],
                "elc_position": promoted["position_elc"],
                "elc_ppg": promoted["ppg_elc"],
                "elc_gd_per_game": promoted[
                    "gd_per_game_elc"
                ],
                "pl_position": promoted["position_pl"],
                "pl_ppg": promoted["ppg_pl"],
                "pl_gd_per_game": promoted[
                    "gd_per_game_pl"
                ],
            }
        )

        return result.sort_values(
            "elc_position"
        ).reset_index(drop=True)

    @staticmethod
    def build_calibration_dataset(
        championship_tables: dict[int, pd.DataFrame],
        premier_league_tables: dict[int, pd.DataFrame],
    ) -> pd.DataFrame:
        transitions = []

        for elc_season, elc_table in championship_tables.items():
            pl_season = elc_season + 1

            if pl_season not in premier_league_tables:
                continue

            transition = (
                PromotionCalibrationService
                .build_transition_dataset(
                    championship=elc_table,
                    premier_league=premier_league_tables[
                        pl_season
                    ],
                    championship_season=elc_season,
                )
            )

            if not transition.empty:
                transitions.append(transition)

        if not transitions:
            return pd.DataFrame()

        return pd.concat(
            transitions,
            ignore_index=True,
        )