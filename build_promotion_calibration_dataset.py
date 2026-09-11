from pathlib import Path

from src.current.clients.football_data_uk_client import (
    FootballDataUkClient,
)
from src.current.services.historical_match_table_service import (
    HistoricalMatchTableService,
)
from src.current.services.promotion_calibration_service import (
    PromotionCalibrationService,
)


OUTPUT_PATH = Path(
    "data/current/processed/promotion_calibration/"
    "championship_to_pl_calibration.csv"
)


def main():
    client = FootballDataUkClient()

    championship_tables = {}
    premier_league_tables = {}

    calibration_seasons = range(2015, 2025)

    print("Coletando Championship...")

    for season in calibration_seasons:
        print(f"E1 {season}/{season + 1}")

        matches = client.get_matches(
            competition_code="E1",
            season=season,
        )

        championship_tables[season] = (
            HistoricalMatchTableService.build_table(
                matches=matches,
                season=season,
            )
        )

    print()
    print("Coletando Premier League...")

    for season in range(2016, 2026):
        print(f"E0 {season}/{season + 1}")

        matches = client.get_matches(
            competition_code="E0",
            season=season,
        )

        premier_league_tables[season] = (
            HistoricalMatchTableService.build_table(
                matches=matches,
                season=season,
            )
        )

    dataset = (
        PromotionCalibrationService
        .build_calibration_dataset(
            championship_tables=championship_tables,
            premier_league_tables=premier_league_tables,
        )
    )

    print()
    print("Dataset de calibração:")
    print(dataset.to_string(index=False))

    print()
    print("Observações:", len(dataset))

    print()
    print("Promoções por temporada:")
    print(
        dataset.groupby(
            ["elc_season", "pl_season"]
        ).size()
    )

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    dataset.to_csv(
        OUTPUT_PATH,
        index=False,
    )

    print()
    print(f"Dataset salvo em: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()