from src.knowledge_base.loader import KnowledgeLoader


def test_load_chance_quality_definition():
    loader = KnowledgeLoader()

    definition = loader.load(
        "src/knowledge/indicators/chance_quality.yaml"
    )

    assert definition["id"] == "chance_quality"
    assert definition["competency"] == "creation"