import pandas as pd

from src.current.services.initial_strength_output_service import (
    InitialStrengthOutputService,
)

from src.current.clients.football_data_client import (
    FootballDataClient,
)
from src.current.services.initial_strength_dataset_service import (
    InitialStrengthDatasetService,
)
from src.current.services.season_strength_service import (
    SeasonStrengthService,
)
from src.current.services.historical_strength_service import (
    HistoricalStrengthService,
)
from src.current.services.initial_strength_service import (
    InitialStrengthService,
)

from src.current.services.initial_strength_pipeline_service import (
    InitialStrengthPipelineService,
)

def main():
    client = FootballDataClient()

    dataset_service = (
        InitialStrengthDatasetService()
    )

    historical = (
        dataset_service.load_historical()
    )

    current_teams_response = (
        client.get_competition_teams(
            competition="PL",
            season=2026,
        )
    )

    current_teams = (
        current_teams_response["teams"]
    )

    latest_historical_season = int(
        historical["season"].max()
    )

    result = (
        InitialStrengthPipelineService
        .build(
            historical=historical,
            current_teams=current_teams,
            latest_historical_season=(
                latest_historical_season
            ),
        )
    )
    
    output_path = (
        InitialStrengthOutputService
        .save_csv(
            dataframe=result,
            competition="PL",
            season=2026,
        )
    )

    print()
    print("=" * 105)
    print(
        "BTS CURRENT — INITIAL STRENGTH "
        "PREMIER LEAGUE 2026/27"
    )
    print("=" * 105)

    print(
        result[
            [
                "initial_rank",
                "team",
                "status",
                "seasons_available",
                "historical_strength",
                "initial_strength",
            ]
        ]
        .round(4)
        .to_string(
            index=False
        )
    )

    print()
    print("=" * 105)
    print("CHECKS")
    print("=" * 105)

    print(
        f"Clubs: {len(result)}"
    )

    print(
        "Returning: "
        f"{(result['status'] == 'returning').sum()}"
    )

    print(
        "Promoted: "
        f"{(result['status'] == 'promoted').sum()}"
    )

    promoted = result[
        result["status"] == "promoted"
    ]

    print()
    print("Promoted clubs:")

    print(
        promoted[
            [
                "team",
                "seasons_available",
                "historical_strength",
                "initial_strength",
            ]
        ]
        .round(4)
        .to_string(
            index=False
        )
    )


if __name__ == "__main__":
    main()