import pytest

from src.knowledge_base.factory import DomainObjectFactory
from src.knowledge_base.loader import KnowledgeLoader
from src.knowledge_base.validator import (
    KnowledgeValidationError,
    KnowledgeValidator,
)


from src.knowledge_base.builder import KnowledgeBaseBuilder


def build_knowledge_graph():
    registry = KnowledgeBaseBuilder().build("src/knowledge")

    return {
        "competencies": dict(registry.competencies),
        "indicators": dict(registry.indicators),
        "evidences": dict(registry.evidences),
        "statistics": dict(registry.statistics),
        "attributes": dict(registry.attributes),
    }

def test_valid_knowledge_graph_passes_validation():
    graph = build_knowledge_graph()
    validator = KnowledgeValidator()

    validator.validate_references(**graph)


def test_unknown_evidence_fails_validation():
    graph = build_knowledge_graph()
    validator = KnowledgeValidator()

    graph["evidences"] = {}

    with pytest.raises(
        KnowledgeValidationError,
        match="unknown evidence",
    ):
        validator.validate_references(**graph)


def test_unknown_statistic_fails_validation():
    graph = build_knowledge_graph()
    validator = KnowledgeValidator()

    graph["statistics"] = {}

    with pytest.raises(
        KnowledgeValidationError,
        match="unknown statistic",
    ):
        validator.validate_references(**graph)