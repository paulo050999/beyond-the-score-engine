from src.current.services.promoted_strength_service import (
    PromotedStrengthService,
)


def test_returns_promoted_baseline_strength():
    strength = (
        PromotedStrengthService
        .get_promoted_strength()
    )

    assert strength == 0.1537


def test_promoted_baseline_is_between_zero_and_one():
    strength = (
        PromotedStrengthService
        .get_promoted_strength()
    )

    assert 0.0 <= strength <= 1.0