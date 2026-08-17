from dataclasses import dataclass


@dataclass(frozen=True)
class RuleDefinition:
    id: str
    name: str
    description: str
    category: str
    implementation: str
    version: str
    status: str