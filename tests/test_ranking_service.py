import pandas as pd
import pytest

from services.ranking_service import generate_ranking


def test_generate_default_ranking():
    dataframe = pd.DataFrame(
        [
            {
                "team": "Argentina",
                "points": 6,
                "goal_difference": 3,
                "goals_for": 5,
            },
            {
                "team": "Brazil",
                "points": 7,
                "goal_difference": 2,
                "goals_for": 4,
            },
            {
                "team": "France",
                "points": 6,
                "goal_difference": 4,
                "goals_for": 6,
            },
        ]
    )

    ranking = generate_ranking(dataframe)

    assert ranking["team"].tolist() == [
        "Brazil",
        "France",
        "Argentina",
    ]

    assert ranking["position"].tolist() == [1, 2, 3]


def test_generate_ranking_does_not_modify_original_dataframe():
    dataframe = pd.DataFrame(
        [
            {
                "team": "Brazil",
                "points": 3,
                "goal_difference": 1,
                "goals_for": 2,
            },
            {
                "team": "Argentina",
                "points": 6,
                "goal_difference": 2,
                "goals_for": 3,
            },
        ]
    )

    original_dataframe = dataframe.copy()

    generate_ranking(dataframe)

    pd.testing.assert_frame_equal(
        dataframe,
        original_dataframe,
    )


def test_generate_ranking_with_custom_criterion():
    dataframe = pd.DataFrame(
        [
            {"team": "Brazil", "bsi_score": 82.5},
            {"team": "Argentina", "bsi_score": 78.4},
            {"team": "France", "bsi_score": 90.1},
        ]
    )

    ranking = generate_ranking(
        dataframe,
        ranking_by=["bsi_score"],
    )

    assert ranking["team"].tolist() == [
        "France",
        "Brazil",
        "Argentina",
    ]


def test_generate_ranking_with_missing_column():
    dataframe = pd.DataFrame(
        [
            {
                "team": "Brazil",
                "points": 3,
            }
        ]
    )

    with pytest.raises(
        ValueError,
        match="Ranking columns not found",
    ):
        generate_ranking(dataframe)