from dataclasses import dataclass


@dataclass(frozen=True)
class StatisticDefinition:
    id: str
    name: str
    description: str
    type: str
    unit: str
    granularity: str
    version: str
    status: str