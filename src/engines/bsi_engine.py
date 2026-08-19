from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from src.engines.rules import RuleExecutorRegistry


class BSIExecutionError(Exception):
    """Raised when a BSI score cannot be evaluated."""


class MissingCompetencyScoreError(BSIExecutionError):
    """Raised when a required competency score is unavailable."""


@dataclass(frozen=True)
class BSIEvaluation:
    score: float
    competency_scores: Mapping[str, float]

    def __post_init__(self):
        object.__setattr__(
            self,
            "competency_scores",
            MappingProxyType(dict(self.competency_scores)),
        )


class OffensiveBSIEngine:
    REQUIRED_COMPETENCIES = (
        "creation",
        "finishing",
    )

    def __init__(
        self,
        rules: RuleExecutorRegistry | None = None,
    ):
        self.rules = rules or RuleExecutorRegistry()

    def evaluate(
        self,
        competency_scores: Mapping[str, float],
    ) -> BSIEvaluation:
        values = []
        weights = []
        used_competency_scores = {}

        for competency_id in self.REQUIRED_COMPETENCIES:
            try:
                score = competency_scores[competency_id]
            except KeyError as exc:
                raise MissingCompetencyScoreError(
                    f"Missing competency score "
                    f"'{competency_id}' for Offensive BSI."
                ) from exc

            used_competency_scores[competency_id] = score
            values.append(score)
            weights.append(1.0)

        score = self.rules.aggregate(
            "weighted_mean",
            values,
            weights,
        )

        return BSIEvaluation(
            score=score,
            competency_scores=used_competency_scores,
        )