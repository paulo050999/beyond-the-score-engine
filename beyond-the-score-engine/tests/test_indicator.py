import pytest
from dataclasses import FrozenInstanceError

from src.domain.models.indicator import IndicatorDefinition


def test_indicator_definition_is_immutable():
    indicator = IndicatorDefinition(
        id="chance_quality",
        name="Chance Quality",
        description="Measures accumulated scoring threat.",
        question="How much scoring danger did the team create?",
        competency_id="creation",
        evidences=(),
        attribute_ids=("quality",),
        normalization_rule="competition_percentile",
        aggregation_rule="weighted_mean",
        availability_rule="all_required_evidences",
        output_minimum=0,
        output_maximum=100,
        version="1.0.0",
        status="experimental",
    )

    with pytest.raises(FrozenInstanceError):
        indicator.id = "another_indicator"