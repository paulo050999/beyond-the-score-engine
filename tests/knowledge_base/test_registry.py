import pytest

from src.knowledge_base.registry import (
    KnowledgeObjectNotFoundError,
    
)
from src.knowledge_base.builder import KnowledgeBaseBuilder


def build_registry():
    return KnowledgeBaseBuilder().build("src/knowledge")


def test_get_indicator():
    registry = build_registry()

    indicator = registry.get_indicator("chance_quality")

    assert indicator.id == "chance_quality"


def test_get_indicators_by_competency():
    registry = build_registry()

    indicators = registry.get_indicators_by_competency(
        "creation"
    )

    assert len(indicators) == 2
    assert tuple(
        indicator.id for indicator in indicators
    ) == (
        "chance_quality",
        "offensive_volume",
    )


def test_get_required_statistics():
    registry = build_registry()

    statistics = registry.get_required_statistics(
        "chance_quality"
    )

    assert len(statistics) == 1
    assert statistics[0].id == "expected_goals"


def test_unknown_indicator_raises_error():
    registry = build_registry()

    with pytest.raises(
        KnowledgeObjectNotFoundError,
        match="unknown_indicator",
    ):
        registry.get_indicator("unknown_indicator")


def test_registry_collections_are_read_only():
    registry = build_registry()

    with pytest.raises(TypeError):
        registry.indicators["another_indicator"] = (
            registry.get_indicator("chance_quality")
        )