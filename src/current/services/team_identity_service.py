import re


class TeamIdentityService:
    ALIASES = {
        "man united": "manchester united",
        "man city": "manchester city",
        "wolves": "wolverhampton wanderers",
        "nott'm forest": "nottingham forest",
        "sheffield utd": "sheffield united",
        "west brom": "west bromwich albion",
        "qpr": "queens park rangers",
        "luton": "luton town",
    }

    @classmethod
    def normalize(cls, name: str) -> str:
        normalized = name.lower().strip()

        normalized = re.sub(
            r"\b(fc|afc|cf|city football club)\b",
            "",
            normalized,
        )

        normalized = re.sub(
            r"[^a-z0-9\s]",
            "",
            normalized,
        )

        normalized = re.sub(
            r"\s+",
            " ",
            normalized,
        ).strip()

        return cls.ALIASES.get(
            normalized,
            normalized,
        )

from src.current.services.team_identity_service import (
    TeamIdentityService,
)


def test_normalizes_fc_suffix():
    assert (
        TeamIdentityService.normalize("Burnley FC")
        == "burnley"
    )


def test_normalizes_known_alias():
    assert (
        TeamIdentityService.normalize("Man United")
        == "manchester united"
    )


def test_normalizes_punctuation():
    assert (
        TeamIdentityService.normalize("Nott'm Forest")
        == "nottingham forest"
    )