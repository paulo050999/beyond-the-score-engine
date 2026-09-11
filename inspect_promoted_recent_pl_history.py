from pathlib import Path

from src.current.clients.historical_pl_fallback_client import (
    HistoricalPlFallbackClient,
)

import pandas as pd

from src.current.clients.football_data_uk_client import (
    FootballDataUkClient,
)
from src.current.services.historical_match_table_service import (
    HistoricalMatchTableService,
)
from src.current.services.season_strength_service import (
    SeasonStrengthService,
)
from src.current.services.team_identity_service import (
    TeamIdentityService,
)


BASE_DIR = Path(__file__).resolve().parent

CALIBRATION_PATH = (
    BASE_DIR
    / "data"
    / "current"
    / "processed"
    / "promotion_calibration"
    / "championship_to_pl_calibration.csv"
)

LOOKBACK_SEASONS = 3

RELATIVE_WEIGHTS = {
    1: 0.50,
    2: 0.30,
    3: 0.20,
}


def calculate_prior_historical_strength(
    prior_seasons: list[dict],
) -> float | None:
    if not prior_seasons:
        return None

    weighted_sum = 0.0
    available_weight = 0.0

    for item in prior_seasons:
        offset = item["offset"]
        weight = RELATIVE_WEIGHTS[offset]

        weighted_sum += (
            item["season_strength"]
            * weight
        )

        available_weight += weight

    return (
        weighted_sum
        / available_weight
    )


def main():
    calibration = pd.read_csv(
        CALIBRATION_PATH
    )

    client = FootballDataUkClient()
    fallback_client = HistoricalPlFallbackClient()
    table_service = (
        HistoricalMatchTableService()
    )
    season_strength_service = (
        SeasonStrengthService()
    )

    prior_pl_seasons_needed = {
        int(elc_season) - offset
        for elc_season
        in calibration["elc_season"]
        for offset
        in range(
            1,
            LOOKBACK_SEASONS + 1,
        )
    }

    post_promotion_seasons_needed = {
        int(pl_season)
        for pl_season
        in calibration["pl_season"]
    }

    required_pl_seasons = sorted(
        prior_pl_seasons_needed
        | post_promotion_seasons_needed
    )

    print()
    print("=" * 115)
    print(
        "COLETANDO E CALCULANDO "
        "SEASON STRENGTH HISTÓRICO"
    )
    print("=" * 115)

    pl_tables = {}

    for season in required_pl_seasons:
        print(
            f"PL {season}/{str(season + 1)[-2:]}..."
        )

        try:
            matches = client.get_matches(
                competition_code="E0",
                season=season,
            )

            source = "football-data.co.uk"

        except Exception as primary_exc:
            print(
                f"Falha na fonte principal "
                f"para PL {season}: "
                f"{primary_exc}"
            )

            try:
                matches = fallback_client.get_matches(
                    season=season,
                )

                source = "github-fallback"

                print(
                    f"Fallback utilizado para "
                    f"PL {season}"
                )

            except Exception as fallback_exc:
                print(
                    f"ERRO nas duas fontes "
                    f"para PL {season}: "
                    f"{fallback_exc}"
                )

                continue

        print(
            f"Fonte utilizada: {source}"
        )

        required_columns = [
            "HomeTeam",
            "AwayTeam",
            "FTHG",
            "FTAG",
        ]

        matches = matches.dropna(
            subset=required_columns
        ).copy()

        table = table_service.build_table(
            matches=matches,
            season=season,
        )

        table["canonical_team"] = (
            table["team"].apply(
                TeamIdentityService.normalize
            )
        )

        table = (
            season_strength_service
            .calculate_season_strength(
                table
            )
        )

        pl_tables[season] = table

    records = []

    for _, promotion in calibration.iterrows():
        canonical_team = (
            promotion["canonical_team"]
        )

        elc_season = int(
            promotion["elc_season"]
        )

        prior_seasons = []

        for offset in range(
            1,
            LOOKBACK_SEASONS + 1,
        ):
            prior_season = (
                elc_season - offset
            )

            if prior_season not in pl_tables:
                continue

            table = pl_tables[
                prior_season
            ]

            club_row = table[
                table["canonical_team"]
                == canonical_team
            ]

            if club_row.empty:
                continue

            row = club_row.iloc[0]

            prior_seasons.append(
                {
                    "offset": offset,
                    "season": prior_season,
                    "season_strength": (
                        row["season_strength"]
                    ),
                    "ppg": row["ppg"],
                    "gd_per_game": (
                        row["gd_per_game"]
                    ),
                }
            )

        prior_historical_strength = (
            calculate_prior_historical_strength(
                prior_seasons
            )
        )

        post_promotion_season = int(
            promotion["pl_season"]
        )

        if post_promotion_season not in pl_tables:
            print(
                "Sem dados para temporada "
                f"pós-promoção {post_promotion_season}: "
                f"{canonical_team}"
            )
            continue

        post_promotion_table = pl_tables[
            post_promotion_season
        ]

        post_promotion_row = post_promotion_table[
            post_promotion_table[
                "canonical_team"
            ] == canonical_team
        ]

        if post_promotion_row.empty:
            raise ValueError(
                "Promoted club not found in "
                f"PL season {post_promotion_season}: "
                f"{canonical_team}"
            )

        post_promotion_strength = (
            post_promotion_row.iloc[0][
                "season_strength"
            ]
        )

        records.append(
            {
                "team": promotion["team"],
                "canonical_team": (
                    canonical_team
                ),
                "elc_season": elc_season,
                "pl_season": int(
                    promotion["pl_season"]
                ),
                "prior_pl_seasons_available": (
                    len(prior_seasons)
                ),
                "prior_historical_strength": (
                    prior_historical_strength
                ),
                "post_promotion_pl_ppg": (
                    promotion["pl_ppg"]
                ),
                "post_promotion_pl_gd_per_game": (
                    promotion[
                        "pl_gd_per_game"
                    ]
                ),
                "post_promotion_season_strength": (
                    post_promotion_strength
                ),
            }
        )

    result = pd.DataFrame(
        records
    )

    with_prior = result[
        result[
            "prior_pl_seasons_available"
        ] > 0
    ].copy()

    without_prior = result[
        result[
            "prior_pl_seasons_available"
        ] == 0
    ].copy()

    print()
    print("=" * 115)
    print(
        "CASOS COM HISTÓRICO PL RECENTE"
    )
    print("=" * 115)

    print(
        with_prior.sort_values(
            by="prior_historical_strength",
            ascending=False,
        ).to_string(
            index=False,
            float_format=(
                lambda value:
                f"{value:.4f}"
            ),
        )
    )

    print()
    print("=" * 115)
    print(
        "CORRELAÇÕES — HISTÓRICO ANTERIOR "
        "VS DESEMPENHO PÓS-PROMOÇÃO"
    )
    print("=" * 115)

    if len(with_prior) >= 2:
        ppg_correlation = (
            with_prior[
                "prior_historical_strength"
            ].corr(
                with_prior[
                    "post_promotion_pl_ppg"
                ]
            )
        )

        gd_correlation = (
            with_prior[
                "prior_historical_strength"
            ].corr(
                with_prior[
                    "post_promotion_pl_gd_per_game"
                ]
            )
        )

        print(
            "Prior Historical Strength "
            "x Post-Promotion PL PPG:"
        )
        print(
            f"{ppg_correlation:.4f}"
        )

        print()
        print(
            "Prior Historical Strength "
            "x Post-Promotion PL GD/Game:"
        )
        print(
            f"{gd_correlation:.4f}"
        )

    print()
    print("=" * 115)
    print(
        "COMPARAÇÃO — COM HISTÓRICO "
        "VS SEM HISTÓRICO"
    )
    print("=" * 115)

    comparison = pd.DataFrame(
        [
            {
                "group": "with_prior_history",
                "observations": len(
                    with_prior
                ),
                "mean_post_pl_ppg": (
                    with_prior[
                        "post_promotion_pl_ppg"
                    ].mean()
                ),
                "median_post_pl_ppg": (
                    with_prior[
                        "post_promotion_pl_ppg"
                    ].median()
                ),
                "mean_post_pl_gd": (
                    with_prior[
                        "post_promotion_pl_gd_per_game"
                    ].mean()
                ),
            },
            {
                "group": "without_prior_history",
                "observations": len(
                    without_prior
                ),
                "mean_post_pl_ppg": (
                    without_prior[
                        "post_promotion_pl_ppg"
                    ].mean()
                ),
                "median_post_pl_ppg": (
                    without_prior[
                        "post_promotion_pl_ppg"
                    ].median()
                ),
                "mean_post_pl_gd": (
                    without_prior[
                        "post_promotion_pl_gd_per_game"
                    ].mean()
                ),
            },
        ]
    )

    print(
        comparison.to_string(
            index=False,
            float_format=(
                lambda value:
                f"{value:.4f}"
            ),
        )
    )

    print()
    print("=" * 115)
    print(
        "VALIDAÇÃO — HISTÓRICO ANTERIOR "
        "VS BASELINE GENÉRICO PROMOVIDO"
    )
    print("=" * 115)

    evaluation = result.dropna(
        subset=[
            "post_promotion_season_strength"
        ]
    ).copy()

    generic_baselines = []

    for index in evaluation.index:
        other_promotions = evaluation.loc[
            evaluation.index != index,
            "post_promotion_season_strength",
        ]

        generic_baselines.append(
            other_promotions.median()
        )

    evaluation[
        "generic_promoted_baseline"
    ] = generic_baselines

    prior_evaluation = evaluation[
        evaluation[
            "prior_pl_seasons_available"
        ] > 0
    ].copy()

    prior_evaluation[
        "prior_absolute_error"
    ] = (
        prior_evaluation[
            "prior_historical_strength"
        ]
        - prior_evaluation[
            "post_promotion_season_strength"
        ]
    ).abs()

    prior_evaluation[
        "baseline_absolute_error"
    ] = (
        prior_evaluation[
            "generic_promoted_baseline"
        ]
        - prior_evaluation[
            "post_promotion_season_strength"
        ]
    ).abs()

    prior_mae = prior_evaluation[
        "prior_absolute_error"
    ].mean()

    baseline_mae = prior_evaluation[
        "baseline_absolute_error"
    ].mean()

    prior_median_error = prior_evaluation[
        "prior_absolute_error"
    ].median()

    baseline_median_error = prior_evaluation[
        "baseline_absolute_error"
    ].median()

    prior_wins = (
        prior_evaluation[
            "prior_absolute_error"
        ]
        <
        prior_evaluation[
            "baseline_absolute_error"
        ]
    ).sum()

    baseline_wins = (
        prior_evaluation[
            "baseline_absolute_error"
        ]
        <
        prior_evaluation[
            "prior_absolute_error"
        ]
    ).sum()

    ties = (
        prior_evaluation[
            "baseline_absolute_error"
        ]
        ==
        prior_evaluation[
            "prior_absolute_error"
        ]
    ).sum()

    print(
        prior_evaluation[
            [
                "team",
                "elc_season",
                "prior_historical_strength",
                "generic_promoted_baseline",
                "post_promotion_season_strength",
                "prior_absolute_error",
                "baseline_absolute_error",
            ]
        ]
        .round(4)
        .to_string(index=False)
    )

    print()
    print("MAE:")
    print(
        f"- Prior Historical Strength: "
        f"{prior_mae:.4f}"
    )
    print(
        f"- Generic Promoted Baseline: "
        f"{baseline_mae:.4f}"
    )

    print()
    print("MEDIAN ABSOLUTE ERROR:")
    print(
        f"- Prior Historical Strength: "
        f"{prior_median_error:.4f}"
    )
    print(
        f"- Generic Promoted Baseline: "
        f"{baseline_median_error:.4f}"
    )

    print()
    print("HEAD-TO-HEAD:")
    print(
        f"- Prior history wins: "
        f"{prior_wins}"
    )
    print(
        f"- Generic baseline wins: "
        f"{baseline_wins}"
    )
    print(
        f"- Ties: "
        f"{ties}"
    )

    print()
    print("=" * 115)
    print(
        "DISTRIBUIÇÃO — SEASON STRENGTH "
        "PÓS-PROMOÇÃO"
    )
    print("=" * 115)

    promoted_strengths = result[
        "post_promotion_season_strength"
    ].dropna()

    promoted_mean = promoted_strengths.mean()
    promoted_median = promoted_strengths.median()
    promoted_std = promoted_strengths.std()

    promoted_q1 = promoted_strengths.quantile(
        0.25
    )

    promoted_q3 = promoted_strengths.quantile(
        0.75
    )

    print(
        f"Observations: "
        f"{len(promoted_strengths)}"
    )

    print(
        f"Mean: "
        f"{promoted_mean:.4f}"
    )

    print(
        f"Median: "
        f"{promoted_median:.4f}"
    )

    print(
        f"Std: "
        f"{promoted_std:.4f}"
    )

    print(
        f"Min: "
        f"{promoted_strengths.min():.4f}"
    )

    print(
        f"Q1: "
        f"{promoted_q1:.4f}"
    )

    print(
        f"Q3: "
        f"{promoted_q3:.4f}"
    )

    print(
        f"Max: "
        f"{promoted_strengths.max():.4f}"
    )

    old_candidate = 0.2342

    mean_absolute_error = (
        promoted_strengths
        - promoted_mean
    ).abs().mean()

    median_absolute_error = (
        promoted_strengths
        - promoted_median
    ).abs().mean()

    old_candidate_absolute_error = (
        promoted_strengths
        - old_candidate
    ).abs().mean()

    print()
    print("=" * 115)
    print(
        "COMPARAÇÃO — CANDIDATOS "
        "A PROMOTED BASELINE"
    )
    print("=" * 115)

    print(
        f"Mean baseline "
        f"({promoted_mean:.4f}) "
        f"-> MAE: "
        f"{mean_absolute_error:.4f}"
    )

    print(
        f"Median baseline "
        f"({promoted_median:.4f}) "
        f"-> MAE: "
        f"{median_absolute_error:.4f}"
    )

    print(
        f"Old candidate "
        f"({old_candidate:.4f}) "
        f"-> MAE: "
        f"{old_candidate_absolute_error:.4f}"
    )

if __name__ == "__main__":
    main()