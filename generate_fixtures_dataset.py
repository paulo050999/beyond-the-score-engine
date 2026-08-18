from src.api.football_api import FootballAPI
from services.fixtures_service import (
    fetch_fixtures_dataset,
    export_fixtures_to_csv,
)


if __name__ == "__main__":
    football_api = FootballAPI()

    league_id = 1
    season = 2022

    fixtures = fetch_fixtures_dataset(
        football_api=football_api,
        league_id=league_id,
        season=season,
    )

    output_path = "data/processed/world_cup_2022_fixtures.csv"

    export_fixtures_to_csv(fixtures, output_path)

    print(f"Dataset gerado com sucesso em: {output_path}")
    print(f"Total de jogos encontrados: {len(fixtures)}")