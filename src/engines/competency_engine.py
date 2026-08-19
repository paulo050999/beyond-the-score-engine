from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from src.engines.rules import RuleExecutorRegistry
from src.knowledge_base.registry import KnowledgeRegistry


class CompetencyExecutionError(Exception):
    """Raised when a competency cannot be evaluated."""


class MissingIndicatorScoreError(CompetencyExecutionError):
    """Raised when a required indicator score is unavailable."""


@dataclass(frozen=True)
class CompetencyEvaluation:
    competency_id: str
    score: float
    indicator_scores: Mapping[str, float]

    def __post_init__(self):
        object.__setattr__(
            self,
            "indicator_scores",
            MappingProxyType(dict(self.indicator_scores)),
        )


class CompetencyEngine:
    def __init__(
        self,
        registry: KnowledgeRegistry,
        rules: RuleExecutorRegistry | None = None,
    ):
        self.registry = registry
        self.rules = rules or RuleExecutorRegistry()

    def evaluate(
        self,
        competency_id: str,
        indicator_scores: Mapping[str, float],
    ) -> CompetencyEvaluation:
        competency = self.registry.get_competency(
            competency_id
        )

        values = []
        weights = []
        used_indicator_scores = {}

        for indicator_id in competency.indicator_ids:
            try:
                score = indicator_scores[indicator_id]
            except KeyError as exc:
                raise MissingIndicatorScoreError(
                    f"Missing indicator score "
                    f"'{indicator_id}' for competency "
                    f"'{competency.id}'."
                ) from exc

            used_indicator_scores[indicator_id] = score
            values.append(score)
            weights.append(1.0)

        score = self.rules.aggregate(
            competency.aggregation_rule,
            values,
            weights,
        )

        return CompetencyEvaluation(
            competency_id=competency.id,
            score=score,
            indicator_scores=used_indicator_scores,
        )