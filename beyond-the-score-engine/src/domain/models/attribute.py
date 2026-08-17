from dataclasses import dataclass


@dataclass(frozen=True)
class AttributeDefinition:
    id: str
    name: str
    description: str
    question: str
    version: str
    status: str