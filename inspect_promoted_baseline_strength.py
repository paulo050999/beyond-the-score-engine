from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent

STANDINGS_DIR = (
    BASE_DIR
    / "data"
    / "current"
    / "processed"
    / "standings"
)

SEASONS = [2023, 2024, 2025]

PPG_WEIGHT = 0.75
GD_PER_GAME_WEIGHT = 0.25

PROMOTED_BASE_PPG = 0.8947368421
PROMOTED_BASE_GD_PER_GAME = -0.8289473684


def normalize_against_season(
    value: float,
    minimum: float,
    maximum: float,
) -> float:
    if maximum == minimum:
        return 0.5

    return (value - minimum) / (maximum - minimum)


def main():
    rows = []

    for season in SEASONS:
        file_path = STANDINGS_DIR / f"PL_{season}.csv"

        if not file_path.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {file_path}"
            )

        standings = pd.read_csv(file_path)

        ppg_min = standings["ppg"].min()
        ppg_max = standings["ppg"].max()

        gd_min = standings["gd_per_game"].min()
        gd_max = standings["gd_per_game"].max()

        normalized_ppg = normalize_against_season(
            PROMOTED_BASE_PPG,
            ppg_min,
            ppg_max,
        )

        normalized_gd = normalize_against_season(
            PROMOTED_BASE_GD_PER_GAME,
            gd_min,
            gd_max,
        )

        baseline_strength = (
            PPG_WEIGHT * normalized_ppg
            + GD_PER_GAME_WEIGHT * normalized_gd
        )

        rows.append(
            {
                "season": season,
                "ppg_min": ppg_min,
                "ppg_max": ppg_max,
                "gd_per_game_min": gd_min,
                "gd_per_game_max": gd_max,
                "promoted_base_ppg": PROMOTED_BASE_PPG,
                "promoted_base_gd_per_game": (
                    PROMOTED_BASE_GD_PER_GAME
                ),
                "normalized_ppg": normalized_ppg,
                "normalized_gd_per_game": normalized_gd,
                "promoted_baseline_strength": baseline_strength,
            }
        )

    result = pd.DataFrame(rows)

    print()
    print("=" * 110)
    print(
        "PROMOTED BASELINE — CONVERSÃO PARA A ESCALA "
        "DE SEASON STRENGTH"
    )
    print("=" * 110)

    print(
        result.to_string(
            index=False,
            float_format=lambda value: f"{value:.4f}",
        )
    )

    print()
    print("=" * 110)
    print("RESUMO DO BASELINE")
    print("=" * 110)

    print(
        "mean_strength:",
        f"{result['promoted_baseline_strength'].mean():.4f}",
    )

    print(
        "median_strength:",
        f"{result['promoted_baseline_strength'].median():.4f}",
    )

    print(
        "min_strength:",
        f"{result['promoted_baseline_strength'].min():.4f}",
    )

    print(
        "max_strength:",
        f"{result['promoted_baseline_strength'].max():.4f}",
    )


if __name__ == "__main__":
    main()