from pathlib import Path

import pandas as pd


class InitialStrengthOutputService:

    DEFAULT_OUTPUT_DIRECTORY = Path(
        "data/current/processed/initial_strength"
    )

    @classmethod
    def save_csv(
        cls,
        dataframe: pd.DataFrame,
        competition: str,
        season: int,
        output_directory: str | Path | None = None,
    ) -> Path:
        directory = (
            Path(output_directory)
            if output_directory is not None
            else cls.DEFAULT_OUTPUT_DIRECTORY
        )

        directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_path = directory / (
            f"{competition}_{season}_"
            "initial_strength.csv"
        )

        dataframe.to_csv(
            output_path,
            index=False,
        )

        return output_path