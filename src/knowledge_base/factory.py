from src.domain.models.attribute import AttributeDefinition
from src.domain.models.competency import CompetencyDefinition
from src.domain.models.evidence import (
    EvidenceDefinition,
    StatisticReference,
)
from src.domain.models.indicator import (
    EvidenceReference,
    IndicatorDefinition,
)
from src.domain.models.statistic import StatisticDefinition


class DomainObjectFactory:
    def create_statistic(self, data: dict) -> StatisticDefinition:
        return StatisticDefinition(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            type=data["type"],
            unit=data["unit"],
            granularity=data["granularity"],
            version=data["version"],
            status=data["status"],
        )

    def create_attribute(self, data: dict) -> AttributeDefinition:
        return AttributeDefinition(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            question=data["question"],
            version=data["version"],
            status=data["status"],
        )

    def create_evidence(self, data: dict) -> EvidenceDefinition:
        statistics = tuple(
            StatisticReference(
                statistic_id=item["statistic"],
                required=item.get("required", True),
                role=item.get("role", "primary"),
            )
            for item in data["statistics"]
        )

        return EvidenceDefinition(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            phenomenon=data["phenomenon"],
            statistics=statistics,
            transformation_rule=data["transformation"]["rule"],
            contribution_direction=data["contribution"]["direction"],
            version=data["version"],
            status=data["status"],
        )

    def create_indicator(self, data: dict) -> IndicatorDefinition:
        evidences = tuple(
            EvidenceReference(
                evidence_id=item["evidence"],
                weight=item.get("weight", 1.0),
                required=item.get("required", True),
                role=item.get("role", "primary"),
            )
            for item in data["evidences"]
        )

        attribute_ids = tuple(
            item["attribute"]
            for item in data.get("attributes", [])
        )

        return IndicatorDefinition(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            question=data["question"],
            competency_id=data["competency"],
            evidences=evidences,
            attribute_ids=attribute_ids,
            normalization_rule=data["normalization"]["rule"],
            aggregation_rule=data["aggregation"]["rule"],
            availability_rule=data["availability"]["rule"],
            output_minimum=data["output"]["minimum"],
            output_maximum=data["output"]["maximum"],
            version=data["version"],
            status=data["status"],
        )

    def create_competency(self, data: dict) -> CompetencyDefinition:
        return CompetencyDefinition(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            question=data["question"],
            indicator_ids=tuple(data["indicators"]),
            aggregation_rule=data["aggregation"]["rule"],
            output_minimum=data["output"]["minimum"],
            output_maximum=data["output"]["maximum"],
            version=data["version"],
            status=data["status"],
        )