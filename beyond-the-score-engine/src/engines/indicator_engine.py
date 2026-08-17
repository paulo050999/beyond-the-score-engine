from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from src.engines.rules import RuleExecutorRegistry
from src.knowledge_base.registry import KnowledgeRegistry


class IndicatorExecutionError(Exception):
    """Raised when an indicator cannot be evaluated."""


class MissingRequiredStatisticError(IndicatorExecutionError):
    """Raised when required match data is unavailable."""


@dataclass(frozen=True)
class IndicatorEvaluation:
    indicator_id: str
    score: float
    evidence_scores: Mapping[str, float]
    used_statistics: Mapping[str, float]

    def __post_init__(self):
        object.__setattr__(
            self,
            "evidence_scores",
            MappingProxyType(dict(self.evidence_scores)),
        )

        object.__setattr__(
            self,
            "used_statistics",
            MappingProxyType(dict(self.used_statistics)),
        )


class IndicatorEngine:
    def __init__(
        self,
        registry: KnowledgeRegistry,
        rules: RuleExecutorRegistry | None = None,
    ):
        self.registry = registry
        self.rules = rules or RuleExecutorRegistry()

    def evaluate(
        self,
        indicator_id: str,
        match_statistics: Mapping[str, float],
        reference_values: Mapping[str, list[float]],
    ) -> IndicatorEvaluation:
        indicator = self.registry.get_indicator(
            indicator_id
        )

        evidence_scores = {}
        used_statistics = {}

        normalized_values = []
        weights = []

        for evidence_reference in indicator.evidences:
            evidence = self.registry.get_evidence(
                evidence_reference.evidence_id
            )

            evidence_value = self._evaluate_evidence(
                evidence,
                match_statistics,
                used_statistics,
            )

            try:
                population = reference_values[evidence.id]
            except KeyError as exc:
                raise IndicatorExecutionError(
                    f"Missing reference population for "
                    f"evidence '{evidence.id}'."
                ) from exc

            normalized_value = self.rules.normalize(
                indicator.normalization_rule,
                evidence_value,
                population,
            )

            evidence_scores[evidence.id] = normalized_value

            normalized_values.append(normalized_value)
            weights.append(evidence_reference.weight)

        score = self.rules.aggregate(
            indicator.aggregation_rule,
            normalized_values,
            weights,
        )

        return IndicatorEvaluation(
            indicator_id=indicator.id,
            score=score,
            evidence_scores=evidence_scores,
            used_statistics=used_statistics,
        )

    def _evaluate_evidence(
        self,
        evidence,
        match_statistics: Mapping[str, float],
        used_statistics: dict,
    ) -> float:
        if len(evidence.statistics) != 1:
            raise IndicatorExecutionError(
                f"Evidence '{evidence.id}' currently requires "
                f"exactly one statistic."
            )

        statistic_reference = evidence.statistics[0]
        statistic_id = statistic_reference.statistic_id

        try:
            raw_value = match_statistics[statistic_id]
        except KeyError as exc:
            raise MissingRequiredStatisticError(
                f"Missing required statistic "
                f"'{statistic_id}' for evidence "
                f"'{evidence.id}'."
            ) from exc

        used_statistics[statistic_id] = raw_value

        return self.rules.transform(
            evidence.transformation_rule,
            raw_value,
        )