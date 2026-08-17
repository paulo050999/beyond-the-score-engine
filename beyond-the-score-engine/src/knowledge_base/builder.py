from pathlib import Path

from src.knowledge_base.factory import DomainObjectFactory
from src.knowledge_base.loader import KnowledgeLoader
from src.knowledge_base.registry import KnowledgeRegistry
from src.knowledge_base.validator import KnowledgeValidator


class KnowledgeBaseBuilder:
    def __init__(self):
        self.loader = KnowledgeLoader()
        self.factory = DomainObjectFactory()
        self.validator = KnowledgeValidator()

    def build(self, knowledge_path: str | Path) -> KnowledgeRegistry:
        base_path = Path(knowledge_path)

        statistics = self._load_category(
            base_path / "statistics",
            self.factory.create_statistic,
        )

        attributes = self._load_category(
            base_path / "attributes",
            self.factory.create_attribute,
        )

        evidences = self._load_category(
            base_path / "evidences",
            self.factory.create_evidence,
        )

        indicators = self._load_category(
            base_path / "indicators",
            self.factory.create_indicator,
        )

        competencies = self._load_category(
            base_path / "competencies",
            self.factory.create_competency,
        )

        graph = {
            "competencies": competencies,
            "indicators": indicators,
            "evidences": evidences,
            "statistics": statistics,
            "attributes": attributes,
        }

        self.validator.validate_references(**graph)

        return KnowledgeRegistry(**graph)

    def _load_category(
        self,
        directory: Path,
        factory_method,
    ) -> dict:
        if not directory.exists():
            raise FileNotFoundError(
                f"Knowledge directory not found: {directory}"
            )

        objects = {}

        for file_path in sorted(directory.glob("*.yaml")):
            data = self.loader.load(file_path)
            knowledge_object = factory_method(data)

            if knowledge_object.id in objects:
                raise ValueError(
                    f"Duplicate knowledge object id: "
                    f"{knowledge_object.id}"
                )

            objects[knowledge_object.id] = knowledge_object

        return objects