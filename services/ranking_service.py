from collections.abc import Sequence

import pandas as pd


DEFAULT_RANKING_CRITERIA = (
    "points",
    "goal_difference",
    "goals_for",
)


def validate_ranking_columns(
    dataframe: pd.DataFrame,
    ranking_by: Sequence[str],
) -> None:
    """Validate whether all ranking criteria exist in the DataFrame."""
    missing_columns = [
        column
        for column in ranking_by
        if column not in dataframe.columns
    ]

    if missing_columns:
        missing = ", ".join(missing_columns)

        raise ValueError(
            f"Ranking columns not found in DataFrame: {missing}"
        )


def normalize_sort_order(
    ascending: bool | Sequence[bool],
    criteria_count: int,
) -> list[bool]:
    """Normalize sorting directions into one value per criterion."""
    if isinstance(ascending, bool):
        return [ascending] * criteria_count

    sort_order = list(ascending)

    if len(sort_order) != criteria_count:
        raise ValueError(
            "The number of sorting directions must match "
            "the number of ranking criteria."
        )

    return sort_order


def generate_ranking(
    dataframe: pd.DataFrame,
    ranking_by: Sequence[str] | None = None,
    ascending: bool | Sequence[bool] = False,
    position_column: str = "position",
    alphabetical_tiebreaker: str | None = "team",
) -> pd.DataFrame:
    """
    Generate a ranked DataFrame using configurable criteria.

    The original DataFrame is not modified.
    """
    criteria = list(ranking_by or DEFAULT_RANKING_CRITERIA)

    if not criteria:
        raise ValueError(
            "At least one ranking criterion must be provided."
        )

    validate_ranking_columns(dataframe, criteria)

    sort_order = normalize_sort_order(
        ascending,
        len(criteria),
    )

    if (
        alphabetical_tiebreaker
        and alphabetical_tiebreaker in dataframe.columns
        and alphabetical_tiebreaker not in criteria
    ):
        criteria.append(alphabetical_tiebreaker)
        sort_order.append(True)

    ranked_dataframe = (
        dataframe.copy()
        .sort_values(
            by=criteria,
            ascending=sort_order,
            kind="mergesort",
        )
        .reset_index(drop=True)
    )

    if position_column in ranked_dataframe.columns:
        ranked_dataframe = ranked_dataframe.drop(
            columns=[position_column]
        )

    ranked_dataframe.insert(
        0,
        position_column,
        range(1, len(ranked_dataframe) + 1),
    )

    return ranked_dataframe