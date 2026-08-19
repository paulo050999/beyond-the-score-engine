from collections.abc import Sequence


class RuleExecutionError(Exception):
    """Raised when an execution rule cannot be applied."""


def identity(values: Sequence[float]) -> float:
    if len(values) != 1:
        raise RuleExecutionError(
            "Identity transformation requires exactly one value."
        )

    return float(values[0])


def ratio(values: Sequence[float]) -> float:
    if len(values) != 2:
        raise RuleExecutionError(
            "Ratio transformation requires exactly two values."
        )

    numerator, denominator = values

    if denominator == 0:
        raise RuleExecutionError(
            "Ratio transformation requires a non-zero denominator."
        )

    return float(numerator) / float(denominator)

def weighted_mean(
    values: Sequence[float],
    weights: Sequence[float],
) -> float:
    if not values:
        raise RuleExecutionError(
            "Weighted mean requires at least one value."
        )

    if len(values) != len(weights):
        raise RuleExecutionError(
            "Values and weights must have the same length."
        )

    total_weight = sum(weights)

    if total_weight == 0:
        raise RuleExecutionError(
            "Weighted mean requires a non-zero total weight."
        )

    return sum(
        value * weight
        for value, weight in zip(values, weights)
    ) / total_weight


def competition_percentile(
    value: float,
    reference_population: Sequence[float],
) -> float:
    if not reference_population:
        raise RuleExecutionError(
            "Competition percentile requires a reference population."
        )

    lower = sum(
        reference < value
        for reference in reference_population
    )

    equal = sum(
        reference == value
        for reference in reference_population
    )

    return (
        (lower + 0.5 * equal)
        / len(reference_population)
        * 100
    )


class RuleExecutorRegistry:
    def __init__(self):
        self._transformations = {
            "identity": identity,
            "ratio": ratio,
}

        self._normalizations = {
            "competition_percentile": competition_percentile,
        }

        self._aggregations = {
            "weighted_mean": weighted_mean,
        }

    def transform(
        self,
        rule_id: str,
        value: float,
    ) -> float:
        try:
            rule = self._transformations[rule_id]
        except KeyError as exc:
            raise RuleExecutionError(
                f"Unknown transformation rule '{rule_id}'."
            ) from exc

        return rule(value)

    def normalize(
        self,
        rule_id: str,
        value: float,
        reference_population: Sequence[float],
    ) -> float:
        try:
            rule = self._normalizations[rule_id]
        except KeyError as exc:
            raise RuleExecutionError(
                f"Unknown normalization rule '{rule_id}'."
            ) from exc

        return rule(
            value,
            reference_population,
        )

    def aggregate(
        self,
        rule_id: str,
        values: Sequence[float],
        weights: Sequence[float],
    ) -> float:
        try:
            rule = self._aggregations[rule_id]
        except KeyError as exc:
            raise RuleExecutionError(
                f"Unknown aggregation rule '{rule_id}'."
            ) from exc

        return rule(values, weights)