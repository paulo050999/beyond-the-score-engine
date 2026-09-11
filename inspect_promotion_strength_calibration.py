import pandas as pd

from src.current.services.promotion_strength_calibration_service import (
    PromotionStrengthCalibrationService,
)


DATASET_PATH = (
    "data/current/processed/promotion_calibration/"
    "championship_to_pl_calibration.csv"
)


def main():
    dataset = pd.read_csv(DATASET_PATH)

    enriched = (
        PromotionStrengthCalibrationService
        .add_transition_metrics(dataset)
    )

    summary = (
        PromotionStrengthCalibrationService
        .summarize_transition_metrics(enriched)
    )

    print()
    print("=== RESUMO DA CALIBRAÇÃO ===")
    print()

    for key, value in summary.items():
        if isinstance(value, float):
            print(f"{key}: {value:.4f}")
        else:
            print(f"{key}: {value}")

    print()
    print("=== TRANSIÇÕES INDIVIDUAIS ===")
    print()

    columns = [
        "team",
        "elc_season",
        "elc_position",
        "elc_ppg",
        "pl_ppg",
        "ppg_delta",
        "ppg_ratio",
        "elc_gd_per_game",
        "pl_gd_per_game",
        "gd_per_game_delta",
    ]

    print(
        enriched[columns]
        .sort_values("ppg_delta")
        .to_string(index=False)
    )

    print()
    print("=== CORRELAÇÕES ===")
    print()

    correlation_columns = [
        "elc_ppg",
        "elc_gd_per_game",
        "pl_ppg",
        "pl_gd_per_game",
        "ppg_delta",
        "ppg_ratio",
    ]

    correlations = (
        enriched[correlation_columns]
        .corr()
    )

    print(correlations.round(3).to_string())

    print()
    print("=== ELC PPG x PL PPG ===")
    print(
        enriched["elc_ppg"]
        .corr(enriched["pl_ppg"])
    )

    print()
    print("=== ELC GD/GAME x PL GD/GAME ===")
    print(
        enriched["elc_gd_per_game"]
        .corr(enriched["pl_gd_per_game"])
    )

    print()
    print("=== ELC PPG x PPG RATIO ===")
    print(
        enriched["elc_ppg"]
        .corr(enriched["ppg_ratio"])
    )

    print()
    print("=== CALIBRAÇÃO POR TEMPORADA ===")
    print()

    season_summary = (
        PromotionStrengthCalibrationService
        .summarize_by_season(enriched)
    )

    print(
        season_summary
        .round(4)
        .to_string(index=False)
    )
    
    print()
    print("=== EXPECTATIVA DE UM PROMOVIDO NA PREMIER LEAGUE ===")
    print()

    promoted_summary = (
        PromotionStrengthCalibrationService
        .summarize_promoted_pl_performance(enriched)
    )

    for key, value in promoted_summary.items():
        if isinstance(value, float):
            print(f"{key}: {value:.4f}")
        else:
            print(f"{key}: {value}")

    print()
    print("=== DESEMPENHO POR ROTA DE PROMOÇÃO ===")
    print()

    promotion_route_summary = (
        PromotionStrengthCalibrationService
        .summarize_by_promotion_route(enriched)
    )

    print(
        promotion_route_summary
        .round(4)
        .to_string(index=False)
    )

if __name__ == "__main__":
    main()

