import pytest
from src.engines.bsi_engine import OffensiveBSIEngine
from src.engines.competency_engine import CompetencyEngine
from src.engines.indicator_engine import IndicatorEngine
from src.knowledge_base.builder import KnowledgeBaseBuilder


def test_match_statistics_to_competencies_pipeline():
    registry = KnowledgeBaseBuilder().build(
        "src/knowledge"
    )

    indicator_engine = IndicatorEngine(registry)
    competency_engine = CompetencyEngine(registry)

    match_statistics = {
        "expected_goals": 2.0,
        "total_shots": 18,
    }

    chance_quality = indicator_engine.evaluate(
        indicator_id="chance_quality",
        match_statistics=match_statistics,
        reference_values={
            "accumulated_goal_threat": [
                0.5,
                1.0,
                1.5,
                2.0,
                2.5,
            ],
        },
    )

    offensive_volume = indicator_engine.evaluate(
        indicator_id="offensive_volume",
        match_statistics=match_statistics,
        reference_values={
            "shot_volume": [
                6,
                8,
                10,
                12,
                14,
                18,
                20,
            ],
        },
    )

    shot_selection = indicator_engine.evaluate(
        indicator_id="shot_selection",
        match_statistics=match_statistics,
        reference_values={
            "xg_per_shot": [
                0.05,
                0.08,
                0.10,
                0.1111111111111111,
                0.15,
            ],
        },
    )

    creation = competency_engine.evaluate(
        competency_id="creation",
        indicator_scores={
            "chance_quality": chance_quality.score,
            "offensive_volume": offensive_volume.score,
        },
    )

    finishing = competency_engine.evaluate(
        competency_id="finishing",
        indicator_scores={
            "shot_selection": shot_selection.score,
        },
    )

    bsi_engine = OffensiveBSIEngine()

    offensive_bsi = bsi_engine.evaluate(
        competency_scores={
            "creation": creation.score,
            "finishing": finishing.score,
        },
    )        

    assert chance_quality.score == pytest.approx(70.0)

    assert offensive_volume.score == pytest.approx(
        78.5714285714
    )

    assert shot_selection.score == pytest.approx(70.0)

    assert creation.score == pytest.approx(
        74.2857142857
    )

    assert finishing.score == pytest.approx(70.0)

    assert offensive_bsi.score == pytest.approx(
        72.14285714285
    )

    assert offensive_bsi.competency_scores == {
        "creation": pytest.approx(74.2857142857),
        "finishing": pytest.approx(70.0),
    }    

