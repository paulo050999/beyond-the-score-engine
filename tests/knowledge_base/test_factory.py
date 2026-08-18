from src.domain.models.attribute import AttributeDefinition
from src.domain.models.competency import CompetencyDefinition
from src.domain.models.evidence import EvidenceDefinition
from src.domain.models.indicator import IndicatorDefinition
from src.domain.models.statistic import StatisticDefinition
from src.knowledge_base.factory import DomainObjectFactory
from src.knowledge_base.loader import KnowledgeLoader


def test_create_statistic_definition_from_yaml():
    loader = KnowledgeLoader()
    factory = DomainObjectFactory()

    data = loader.load(
        "src/knowledge/statistics/expected_goals.yaml"
    )

    statistic = factory.create_statistic(data)

    assert isinstance(statistic, StatisticDefinition)
    assert statistic.id == "expected_goals"
    assert statistic.type == "continuous"
    assert statistic.granularity == "team_match"


def test_create_attribute_definition_from_yaml():
    loader = KnowledgeLoader()
    factory = DomainObjectFactory()

    data = loader.load(
        "src/knowledge/attributes/quality.yaml"
    )

    attribute = factory.create_attribute(data)

    assert isinstance(attribute, AttributeDefinition)
    assert attribute.id == "quality"


def test_create_evidence_definition_from_yaml():
    loader = KnowledgeLoader()
    factory = DomainObjectFactory()

    data = loader.load(
        "src/knowledge/evidences/accumulated_goal_threat.yaml"
    )

    evidence = factory.create_evidence(data)

    assert isinstance(evidence, EvidenceDefinition)
    assert evidence.id == "accumulated_goal_threat"

    assert len(evidence.statistics) == 1
    assert evidence.statistics[0].statistic_id == "expected_goals"

    assert evidence.transformation_rule == "identity"
    assert evidence.contribution_direction == "positive"


def test_create_indicator_definition_from_yaml():
    loader = KnowledgeLoader()
    factory = DomainObjectFactory()

    data = loader.load(
        "src/knowledge/indicators/chance_quality.yaml"
    )

    indicator = factory.create_indicator(data)

    assert isinstance(indicator, IndicatorDefinition)
    assert indicator.id == "chance_quality"
    assert indicator.competency_id == "creation"
    assert indicator.attribute_ids == ("quality",)

    assert len(indicator.evidences) == 1
    assert (
        indicator.evidences[0].evidence_id
        == "accumulated_goal_threat"
    )


def test_create_competency_definition_from_yaml():
    loader = KnowledgeLoader()
    factory = DomainObjectFactory()

    data = loader.load(
        "src/knowledge/competencies/creation.yaml"
    )

    competency = factory.create_competency(data)

    assert isinstance(competency, CompetencyDefinition)
    assert competency.id == "creation"
    assert competency.indicator_ids == (
    "chance_quality",
    "offensive_volume",
)