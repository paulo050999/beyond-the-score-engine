from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class CompetencyDefinition:
    id: str
    name: str
    description: str
    question: str

    indicator_ids: Tuple[str, ...]
    aggregation_rule: str

    output_minimum: float
    output_maximum: float

    version: str
    status: str