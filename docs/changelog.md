# Changelog

All notable changes to this project will be documented in this file.

This project follows Semantic Versioning and a sprint-based development workflow.

---

# [0.5.0-dev] - Sprint 5 - Football Performance Model

## Architecture

- Introduced the Football Performance Model (FPM) as the project's primary analytical framework.
- Repositioned the Beyond Score Index (BSI) as an implementation built on top of the FPM.
- Introduced the Football Knowledge Base (FKB).
- Separated football domain knowledge from execution code.
- Introduced a declarative YAML-based knowledge architecture.
- Defined the Domain Object lifecycle.
- Defined the relationship between Competencies, Indicators, Evidences, Statistics and Attributes.

## Domain Model

- Added immutable domain objects for:
  - Competencies
  - Indicators
  - Evidences
  - Statistics
  - Attributes
  - Rules
- Defined explicit relationships between football knowledge objects.
- Introduced version and status metadata for knowledge definitions.

## Football Knowledge Base

- Added `KnowledgeLoader`.
- Added `DomainObjectFactory`.
- Added `KnowledgeValidator`.
- Added read-only `KnowledgeRegistry`.
- Added `KnowledgeBaseBuilder`.
- Added reference validation across knowledge objects.
- Added YAML definitions for football knowledge.

## Indicator Engine

- Added generic `IndicatorEngine`.
- Added reusable rule execution.
- Added evidence evaluation.
- Added statistic dependency resolution.
- Added normalization support.
- Added weighted indicator aggregation.
- Added traceability of evidence scores and statistics used.

## Indicators

### Chance Quality

- Implemented Chance Quality.
- Defined Expected Goals as statistical evidence for accumulated goal threat.
- Removed xG per shot from Chance Quality.
- Assigned shot-selection analysis to the Finishing competency.

### Offensive Volume

- Implemented initial Offensive Volume model.
- Added Shot Volume evidence.
- Added Shot Accuracy Pressure evidence.
- Added Total Shots statistic definition.
- Added Shots on Target statistic definition.
- Added Intensity attribute definition.
- Added Offensive Volume to the Creation competency.
- Marked the current composition as experimental pending conceptual review.

## Integration

- Added MatchStatistics adapter for the Indicator Engine.
- Added end-to-end MatchStatistics → Chance Quality integration.
- Confirmed that multiple indicators can execute through the same generic engine without indicator-specific execution logic.

## Documentation

- Added Football Performance Model documentation.
- Added Football Knowledge Base documentation.
- Added Domain Model documentation.
- Added Indicator Specification standard.
- Added BSI architecture documentation.
- Updated README to reflect the Sprint 5 architecture.
- Flattened repository structure for improved GitHub presentation.

## Tests

- Expanded the automated test suite from 15 tests to 41 passing tests.
- Added tests for Domain Objects.
- Added KnowledgeLoader tests.
- Added DomainObjectFactory tests.
- Added KnowledgeValidator tests.
- Added KnowledgeRegistry tests.
- Added KnowledgeBaseBuilder tests.
- Added IndicatorEngine tests.
- Added MatchStatistics adapter tests.
- Added integration pipeline tests.
- Added Offensive Volume execution coverage.

## Current Development Focus

- Review the final conceptual composition of Offensive Volume.
- Complete essential Football Performance Model indicators.
- Process real European competition data.
- Generate competency scores.
- Implement BSI on top of competency scores.
- Generate partial and complete round rankings.
- Handle postponed fixtures without penalizing teams.
- Publish the first functional Beyond the Score web interface.

# [0.4.5] - Sprint 4.5 - API Coverage Audit

## Added

- MatchStatistics domain model.
- StatisticsService for fixture statistics normalization.
- API Coverage Audit module.
- CoverageReport module.
- Markdown report export.
- JSON report export.
- Statistics mapping constants.
- Automatic API coverage analysis.
- Coverage reporting pipeline.

## Changed

- Refactored statistics normalization architecture.
- Centralized API statistics mapping.
- Improved separation of responsibilities.
- Improved project modularity.

## Tests

- Added StatisticsService unit tests.
- API integration validation.
- Total automated test suite expanded to 15 passing tests.

---

# [0.4.0] - Sprint 4 - Feature Engineering

## Added

- Derived performance metrics.
- Ranking Service.
- Automated unit tests.
- Clean Sheets metric.
- Failed To Score metric.
- Team Statistics Service.
- Team statistics dataset generation.
- Initial football analytics pipeline.

## Changed

- Refactored Team Statistics Service.
- Improved modularity.
- Improved statistics calculation.
- Repository presentation redesigned.
- Project documentation improved.
- Professional project README.

## Internal

- Introduced reusable ranking engine.

---

# [0.3.0] - Sprint 3 - Data Foundation

## Added

- Fixture normalization.
- Fixtures dataset generation.
- CSV export service.
- Dataset validation service.
- World Cup 2022 dataset generation.
- Validation pipeline.

## Changed

- Standardized data directory structure.
- Improved services organization.

---

# [0.2.0] - Sprint 2 - Core API Layer

## Added

- Centralized FootballAPI class.
- Compatibility wrapper.
- Services layer.
- AGENTS documentation.

## Changed

- API abstraction.
- Improved project architecture.

---

# [0.1.0] - Sprint 1 - Genesis

## Added

- Initial repository structure.
- Vision document.
- Metrics document.
- Project documentation.
- Basic API integration.