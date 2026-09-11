import pandas as pd

from src.current.services.initial_strength_output_service import (
    InitialStrengthOutputService,
)


def test_saves_initial_strength_csv(
    tmp_path,
):
    dataframe = pd.DataFrame(
        [
            {
                "initial_rank": 1,
                "team": "Test FC",
                "status": "returning",
                "initial_strength": 0.9000,
            }
        ]
    )

    output_path = (
        InitialStrengthOutputService
        .save_csv(
            dataframe=dataframe,
            competition="PL",
            season=2026,
            output_directory=tmp_path,
        )
    )

    assert output_path.exists()

    assert (
        output_path.name
        == "PL_2026_initial_strength.csv"
    )

    saved = pd.read_csv(
        output_path
    )

    assert len(saved) == 1
    assert saved.iloc[0]["team"] == "Test FC"
    assert (
        saved.iloc[0]["initial_strength"]
        == 0.9
    )


def test_creates_output_directory(
    tmp_path,
):
    output_directory = (
        tmp_path
        / "nested"
        / "initial_strength"
    )

    dataframe = pd.DataFrame(
        [
            {
                "team": "Test FC",
                "initial_strength": 0.5,
            }
        ]
    )

    output_path = (
        InitialStrengthOutputService
        .save_csv(
            dataframe=dataframe,
            competition="PL",
            season=2026,
            output_directory=(
                output_directory
            ),
        )
    )

    assert output_directory.exists()
    assert output_path.exists()