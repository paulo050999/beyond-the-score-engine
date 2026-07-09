import pandas as pd

from services.validation_service import validate_fixtures_dataset


if __name__ == "__main__":
    file_path = "data/processed/world_cup_2022_fixtures.csv"

    df = pd.read_csv(file_path)

    validate_fixtures_dataset(df)

    print(f"Arquivo validado: {file_path}")