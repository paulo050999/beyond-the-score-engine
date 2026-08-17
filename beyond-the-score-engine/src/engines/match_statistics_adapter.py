class MatchStatisticsAdapter:
    def to_indicator_input(self, match_statistics) -> dict[str, float]:
        data = {}

        expected_goals = getattr(
            match_statistics,
            "expected_goals",
            None,
        )

        if expected_goals is not None:
            data["expected_goals"] = float(expected_goals)

        return data