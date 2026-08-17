from src.knowledge_base.builder import KnowledgeBaseBuilder
from src.knowledge_base.registry import KnowledgeRegistry


def test_build_knowledge_registry():
    builder = KnowledgeBaseBuilder()

    registry = builder.build("src/knowledge")

    assert isinstance(registry, KnowledgeRegistry)


def test_builder_loads_chance_quality():
    builder = KnowledgeBaseBuilder()

    registry = builder.build("src/knowledge")

    indicator = registry.get_indicator("chance_quality")

    assert indicator.id == "chance_quality"


def test_builder_resolves_required_statistics():
    builder = KnowledgeBaseBuilder()

    registry = builder.build("src/knowledge")

    statistics = registry.get_required_statistics(
        "chance_quality"
    )

    assert len(statistics) == 1
    assert statistics[0].id == "expected_goals"


def test_builder_loads_creation_competency():
    builder = KnowledgeBaseBuilder()

    registry = builder.build("src/knowledge")

    competency = registry.get_competency("creation")

    assert competency.id == "creation"
    assert competency.indicator_ids == (
    "chance_quality",
    "offensive_volume",
)