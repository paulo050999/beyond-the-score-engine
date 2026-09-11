from pathlib import Path

import pandas as pd

from src.current.services.season_strength_service import SeasonStrengthService
from src.current.services.historical_strength_service import HistoricalStrengthService


BASE_DIR = Path(__file__).resolve().parent

STANDINGS_DIR = (
    BASE_DIR
    / "data"
    / "current"
    / "processed"
    / "standings"
)

SEASONS = [2023, 2024, 2025]


def load_season_standings(season: int) -> pd.DataFrame:
    file_path = STANDINGS_DIR / f"PL_{season}.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {file_path}"
        )

    df = pd.read_csv(file_path)

    required_columns = {
        "season",
        "team_id",
        "team",
        "ppg",
        "gd_per_game",
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"PL_{season}.csv está sem as colunas obrigatórias: "
            f"{sorted(missing_columns)}"
        )

    return df


def main():
    season_strength_service = SeasonStrengthService()
    historical_strength_service = HistoricalStrengthService()

    season_strength_frames = []

    for season in SEASONS:
        standings = load_season_standings(season)

        season_strength = (
            season_strength_service.calculate_season_strength(
                standings
            )
        )

        season_strength_frames.append(
            season_strength[
                [
                    "team_id",
                    "team",
                    "season",
                    "ppg",
                    "gd_per_game",
                    "normalized_ppg",
                    "normalized_gd_per_game",
                    "season_strength",
                ]
            ].copy()
        )

    all_seasons = pd.concat(
        season_strength_frames,
        ignore_index=True,
    )

    historical_strength = (
        historical_strength_service.calculate_historical_strength(
            all_seasons
        )
    )

    historical_strength = historical_strength.sort_values(
        by=[
            "historical_strength",
            "seasons_available",
            "team",
        ],
        ascending=[False, False, True],
    ).reset_index(drop=True)

    historical_strength.insert(
        0,
        "historical_rank",
        range(1, len(historical_strength) + 1),
    )

    print("\n" + "=" * 100)
    print("HISTORICAL STRENGTH — PREMIER LEAGUE 2023/24 A 2025/26")
    print("=" * 100)

    print(
        historical_strength.to_string(
            index=False,
            float_format=lambda value: f"{value:.4f}",
        )
    )

    print("\n" + "=" * 100)
    print("DISTRIBUIÇÃO POR QUANTIDADE DE TEMPORADAS DISPONÍVEIS")
    print("=" * 100)

    seasons_distribution = (
        historical_strength["seasons_available"]
        .value_counts()
        .sort_index()
        .rename_axis("seasons_available")
        .reset_index(name="clubs")
    )

    print(seasons_distribution.to_string(index=False))

    print("\n" + "=" * 100)
    print("CLUBES COM HISTÓRICO PARCIAL")
    print("=" * 100)

    partial_history = historical_strength[
        historical_strength["seasons_available"] < len(SEASONS)
    ]

    if partial_history.empty:
        print("Nenhum clube com histórico parcial.")
    else:
        print(
            partial_history.to_string(
                index=False,
                float_format=lambda value: f"{value:.4f}",
            )
        )

    print("\n" + "=" * 100)
    print("DETALHE DAS TEMPORADAS DOS CLUBES COM HISTÓRICO PARCIAL")
    print("=" * 100)

    partial_team_ids = set(partial_history["team_id"])

    partial_details = all_seasons[
        all_seasons["team_id"].isin(partial_team_ids)
    ].sort_values(
        by=["team", "season"]
    )

    if partial_details.empty:
        print("Nenhum detalhe para exibir.")
    else:
        print(
            partial_details.to_string(
                index=False,
                float_format=lambda value: f"{value:.4f}",
            )
        )


if __name__ == "__main__":
    main()