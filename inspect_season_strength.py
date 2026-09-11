from pathlib import Path

import pandas as pd

from src.current.services.season_strength_service import (
    SeasonStrengthService,
)


BASE_PATH = Path("data/current/processed/standings")

SEASONS = [2023, 2024, 2025]


def main():
    for season in SEASONS:
        path = BASE_PATH / f"PL_{season}.csv"

        dataset = pd.read_csv(path)

        result = (
            SeasonStrengthService
            .calculate_season_strength(dataset)
        )

        display = (
            result[
                [
                    "season",
                    "position",
                    "team",
                    "ppg",
                    "gd_per_game",
                    "normalized_ppg",
                    "normalized_gd_per_game",
                    "season_strength",
                ]
            ]
            .sort_values(
                "season_strength",
                ascending=False,
            )
            .reset_index(drop=True)
        )

        display.insert(
            0,
            "strength_rank",
            range(1, len(display) + 1),
        )

        print()
        print("=" * 90)
        print(
            f"SEASON STRENGTH — "
            f"{season}/{season + 1}"
        )
        print("=" * 90)
        print()

        print(
            display
            .round(4)
            .to_string(index=False)
        )


if __name__ == "__main__":
    main()