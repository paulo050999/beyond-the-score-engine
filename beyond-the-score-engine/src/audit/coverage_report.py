import json
from pathlib import Path
from typing import Any


class CoverageReport:
    @staticmethod
    def print_console(result: dict[str, Any]) -> None:
        print("\nAPI Coverage Audit")
        print("------------------")
        print(f"League ID: {result['league_id']}")
        print(f"Season: {result['season']}")
        print(f"Fixtures audited: {result['audited_fixtures']}")

        print("\nCoverage:")

        for field_name, field_data in result["coverage"].items():
            available = field_data["available"]
            total = field_data["total"]
            coverage = field_data["coverage"]

            print(
                f"{field_name:.<25} "
                f"{available}/{total} ({coverage}%)"
            )

    @staticmethod
    def export_markdown(
        result: dict[str, Any],
        output_path: str | Path,
    ) -> Path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        lines = [
            "# API Coverage Report",
            "",
            "## Audit Summary",
            "",
            f"- **League ID:** {result['league_id']}",
            f"- **Season:** {result['season']}",
            (
                "- **Requested sample size:** "
                f"{result['requested_sample_size']}"
            ),
            (
                "- **Audited fixtures:** "
                f"{result['audited_fixtures']}"
            ),
            "",
            "## Statistics Coverage",
            "",
            "| Statistic | Available | Total | Coverage |",
            "|---|---:|---:|---:|",
        ]

        for field_name, field_data in result["coverage"].items():
            readable_name = field_name.replace("_", " ").title()
            available = field_data["available"]
            total = field_data["total"]
            coverage = field_data["coverage"]

            lines.append(
                f"| {readable_name} | "
                f"{available} | "
                f"{total} | "
                f"{coverage}% |"
            )

        lines.extend(
            [
                "",
                "## Interpretation",
                "",
                (
                    "A statistic is considered covered when its field is "
                    "present in the raw API response for the audited fixture."
                ),
                "",
                (
                    "Coverage does not indicate that an event occurred. "
                    "For example, a red-card field may be present even when "
                    "its value is null because no red card occurred."
                ),
                "",
                "---",
                "",
                "Generated automatically by Beyond the Score.",
            ]
        )

        path.write_text(
            "\n".join(lines),
            encoding="utf-8",
        )

        return path

    @staticmethod
    def export_json(
        result: dict[str, Any],
        output_path: str | Path,
    ) -> Path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                result,
                file,
                ensure_ascii=False,
                indent=2,
            )

        return path