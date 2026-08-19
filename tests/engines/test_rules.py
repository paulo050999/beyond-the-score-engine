import pytest

from src.engines.rules import (
    RuleExecutionError,
    RuleExecutorRegistry,
)


def test_ratio_transformation():
    rules = RuleExecutorRegistry()

    result = rules.transform(
        "ratio",
        [2.0, 10.0],
    )

    assert result == pytest.approx(0.2)


def test_ratio_rejects_zero_denominator():
    rules = RuleExecutorRegistry()

    with pytest.raises(
        RuleExecutionError,
        match="non-zero denominator",
    ):
        rules.transform(
            "ratio",
            [2.0, 0.0],
        )