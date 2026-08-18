from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from src.domain.models.attribute import AttributeDefinition
from src.domain.models.competency import CompetencyDefinition
from src.domain.models.evidence import EvidenceDefinition
from src.domain.models.indicator import IndicatorDefinition
from src.domain.models.statistic import StatisticDefinition


class KnowledgeObjectNotFoundError(Exception):
    """Raised when a requested knowledge object does not exist."""


@dataclass(frozen=True)
class KnowledgeRegistry:
    competencies: Mapping[str, CompetencyDefinition]
    indicators: Mapping[str, IndicatorDefinition]
    evidences: Mapping[str, EvidenceDefinition]
    statistics: Mapping[str, StatisticDefinition]
    attributes: Mapping[str, AttributeDefinition]

    def __post_init__(self):
        object.__setattr__(
            self,
            "competencies",
            MappingProxyType(dict(self.competencies)),
        )
        object.__setattr__(
            self,
            "indicators",
            MappingProxyType(dict(self.indicators)),
        )
        object.__setattr__(
            self,
            "evidences",
            MappingProxyType(dict(self.evidences)),
        )
        object.__setattr__(
            self,
            "statistics",
            MappingProxyType(dict(self.statistics)),
        )
        object.__setattr__(
            self,
            "attributes",
            MappingProxyType(dict(self.attributes)),
        )

    def get_competency(
        self,
        competency_id: str,
    ) -> CompetencyDefinition:
        return self._get(
            self.competencies,
            "competency",
            competency_id,
        )

    def get_indicator(
        self,
        indicator_id: str,
    ) -> IndicatorDefinition:
        return self._get(
            self.indicators,
            "indicator",
            indicator_id,
        )

    def get_evidence(
        self,
        evidence_id: str,
    ) -> EvidenceDefinition:
        return self._get(
            self.evidences,
            "evidence",
            evidence_id,
        )

    def get_statistic(
        self,
        statistic_id: str,
    ) -> StatisticDefinition:
        return self._get(
            self.statistics,
            "statistic",
            statistic_id,
        )

    def get_attribute(
        self,
        attribute_id: str,
    ) -> AttributeDefinition:
        return self._get(
            self.attributes,
            "attribute",
            attribute_id,
        )

    def get_indicators_by_competency(
        self,
        competency_id: str,
    ) -> tuple[IndicatorDefinition, ...]:
        competency = self.get_competency(competency_id)

        return tuple(
            self.get_indicator(indicator_id)
            for indicator_id in competency.indicator_ids
        )

    def get_required_statistics(
        self,
        indicator_id: str,
    ) -> tuple[StatisticDefinition, ...]:
        indicator = self.get_indicator(indicator_id)

        statistic_ids = []

        for evidence_reference in indicator.evidences:
            evidence = self.get_evidence(
                evidence_reference.evidence_id
            )

            for statistic_reference in evidence.statistics:
                if (
                    statistic_reference.required
                    and statistic_reference.statistic_id
                    not in statistic_ids
                ):
                    statistic_ids.append(
                        statistic_reference.statistic_id
                    )

        return tuple(
            self.get_statistic(statistic_id)
            for statistic_id in statistic_ids
        )

    @staticmethod
    def _get(
        collection: Mapping,
        category: str,
        object_id: str,
    ):
        try:
            return collection[object_id]
        except KeyError as exc:
            raise KnowledgeObjectNotFoundError(
                f"Unknown {category} '{object_id}'."
            ) from exc