from src.domain.models.competency import CompetencyDefinition
from src.domain.models.evidence import EvidenceDefinition
from src.domain.models.indicator import IndicatorDefinition


class KnowledgeValidationError(Exception):
    """Raised when the knowledge graph contains invalid references."""


class KnowledgeValidator:
    def validate_references(
        self,
        competencies: dict,
        indicators: dict,
        evidences: dict,
        statistics: dict,
        attributes: dict,
    ) -> None:
        self._validate_competencies(
            competencies,
            indicators,
        )

        self._validate_indicators(
            indicators,
            competencies,
            evidences,
            attributes,
        )

        self._validate_evidences(
            evidences,
            statistics,
        )

    def _validate_competencies(
        self,
        competencies: dict,
        indicators: dict,
    ) -> None:
        for competency in competencies.values():
            self._validate_competency(
                competency,
                indicators,
            )

    def _validate_competency(
        self,
        competency: CompetencyDefinition,
        indicators: dict,
    ) -> None:
        for indicator_id in competency.indicator_ids:
            if indicator_id not in indicators:
                raise KnowledgeValidationError(
                    f"Competency '{competency.id}' references "
                    f"unknown indicator '{indicator_id}'."
                )

    def _validate_indicators(
        self,
        indicators: dict,
        competencies: dict,
        evidences: dict,
        attributes: dict,
    ) -> None:
        for indicator in indicators.values():
            self._validate_indicator(
                indicator,
                competencies,
                evidences,
                attributes,
            )

    def _validate_indicator(
        self,
        indicator: IndicatorDefinition,
        competencies: dict,
        evidences: dict,
        attributes: dict,
    ) -> None:
        if indicator.competency_id not in competencies:
            raise KnowledgeValidationError(
                f"Indicator '{indicator.id}' references "
                f"unknown competency '{indicator.competency_id}'."
            )

        for evidence_reference in indicator.evidences:
            if evidence_reference.evidence_id not in evidences:
                raise KnowledgeValidationError(
                    f"Indicator '{indicator.id}' references "
                    f"unknown evidence "
                    f"'{evidence_reference.evidence_id}'."
                )

        for attribute_id in indicator.attribute_ids:
            if attribute_id not in attributes:
                raise KnowledgeValidationError(
                    f"Indicator '{indicator.id}' references "
                    f"unknown attribute '{attribute_id}'."
                )

    def _validate_evidences(
        self,
        evidences: dict,
        statistics: dict,
    ) -> None:
        for evidence in evidences.values():
            self._validate_evidence(
                evidence,
                statistics,
            )

    def _validate_evidence(
        self,
        evidence: EvidenceDefinition,
        statistics: dict,
    ) -> None:
        for statistic_reference in evidence.statistics:
            if statistic_reference.statistic_id not in statistics:
                raise KnowledgeValidationError(
                    f"Evidence '{evidence.id}' references "
                    f"unknown statistic "
                    f"'{statistic_reference.statistic_id}'."
                )