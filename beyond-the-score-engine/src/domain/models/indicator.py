from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class EvidenceReference:
    evidence_id: str
    weight: float = 1.0
    required: bool = True
    role: str = "primary"


@dataclass(frozen=True)
class IndicatorDefinition:
    id: str
    name: str
    description: str
    question: str

    competency_id: str

    evidences: Tuple[EvidenceReference, ...]
    attribute_ids: Tuple[str, ...]

    normalization_rule: str
    aggregation_rule: str
    availability_rule: str

    output_minimum: float
    output_maximum: float

    version: str
    status: str