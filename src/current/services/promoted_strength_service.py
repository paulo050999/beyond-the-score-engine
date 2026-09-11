class PromotedStrengthService:

    PROMOTED_BASELINE_STRENGTH = 0.1537

    @classmethod
    def get_promoted_strength(
        cls,
    ) -> float:
        return cls.PROMOTED_BASELINE_STRENGTH