from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class MatchStatistics:
    possession: float | None = None
    shots: int | None = None
    shots_on_target: int | None = None
    shots_off_target: int | None = None
    blocked_shots: int | None = None
    corners: int | None = None
    fouls: int | None = None
    yellow_cards: int | None = None
    red_cards: int | None = None
    passes: int | None = None
    accurate_passes: int | None = None
    pass_accuracy: float | None = None
    offsides: int | None = None
    goalkeeper_saves: int | None = None
    expected_goals: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)