import pandas as pd


REQUIRED_COLUMNS = [
    "fixture_id",
    "date",
    "home_team",
    "away_team",
    "home_goals",
    "away_goals",
]


def validate_fixtures_dataset(df: pd.DataFrame):
    # Colunas obrigatórias
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Colunas ausentes: {missing}")

    # IDs únicos
    if not df["fixture_id"].is_unique:
        raise ValueError("Existem fixture_id duplicados.")

    # Quantidade mínima
    if len(df) < 64:
        raise ValueError("Dataset incompleto.")

    # Datas válidas
    pd.to_datetime(df["date"], errors="raise")

    print("✔ Dataset válido!")