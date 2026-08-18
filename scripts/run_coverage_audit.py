from src.audit.api_coverage_audit import APICoverageAudit
from src.audit.coverage_report import CoverageReport


def main() -> None:
    audit = APICoverageAudit()

    result = audit.audit_competition(
        league_id=39,
        season=2024,
        sample_size=5,
    )

    CoverageReport.print_console(result)

    markdown_path = CoverageReport.export_markdown(
        result,
        "docs/DATA_COVERAGE.md",
    )

    json_path = CoverageReport.export_json(
        result,
        "reports/coverage_report.json",
    )

    print("\nReports generated:")
    print(f"- Markdown: {markdown_path}")
    print(f"- JSON: {json_path}")


if __name__ == "__main__":
    main()