from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class StatisticReference:
    statistic_id: str
    required: bool = True
    role: str = "primary"


@dataclass(frozen=True)
class EvidenceDefinition:
    id: str
    name: str
    description: str
    phenomenon: str
    statistics: Tuple[StatisticReference, ...]
    transformation_rule: str
    contribution_direction: str
    version: str
    status: str