# ⚽ Beyond the Score

<div align="center">

**Football performance beyond the final score.**

*A data-driven football analytics engine designed to transform match statistics into interpretable performance knowledge.*

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Active-success)
![Milestone](https://img.shields.io/badge/Ranking%20Zero-v1-success)
![Tests](https://img.shields.io/badge/Tests-95%20Passing-success)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

# 📖 About

**Beyond the Score (BTS)** is an open-source football analytics project focused on answering a simple question:

> **How well did a team actually play, regardless of the final result?**

Traditional football analysis often starts from goals, points and match outcomes.

Beyond the Score takes a different approach.

The project models football performance as a set of fundamental competencies supported by observable statistical evidence, while also building reproducible competition-level rankings that separate prior strength from current performance.

Its central principle is:

> **Performance ≠ Result.**

A team can win without performing well.

A team can lose while displaying strong underlying performance.

Beyond the Score aims to capture that distinction through transparent, multidimensional and interpretable analytical models.

---

# 🧭 Project Tracks

The project is currently organized into two complementary development tracks.

## BTS Lab / Engine

Historical experimentation, feature engineering, indicator validation and development of the broader **Football Performance Model**.

Main areas include:

- canonical match statistics;
- Football Knowledge Base;
- Indicator Engine;
- competency evaluation;
- Beyond Score Index;
- historical and experimental analysis.

## BTS Current

Operational layer focused on current competitions using reproducible free-data pipelines.

The first completed milestone is:

> **Premier League 2026/27 — Ranking Zero / Initial Strength v1**

Ranking Zero represents the prior strength of each club **before current-season results are incorporated**.

The next milestone is the **Current Ranking**, where Ranking Zero becomes the prior and is progressively updated using current-season evidence.

---

# 🏁 Ranking Zero — Premier League 2026/27

The first BTS Current ranking is now implemented, tested and exported.

Output:

```text
data/current/processed/initial_strength/PL_2026_initial_strength.csv
```

The pipeline produces one `initial_strength` value for each Premier League club and a tie-aware `initial_rank`.

## Returning Clubs

For clubs with recent Premier League history, each historical season receives a **Season Strength**:

```text
Season Strength =
75% normalized PPG
+
25% normalized Goal Difference per Game
```

Normalization is min-max **within each individual season**.

Historical seasons are then combined using:

```text
2023/24 → 20%
2024/25 → 30%
2025/26 → 50%
```

When a club has fewer available seasons, only the available weights are renormalized.

Missing seasons are **not treated as zero**.

This allows historical strength to represent the evidence that actually exists without artificially penalizing clubs for seasons in which they were outside the Premier League.

## Promoted Clubs

Promoted teams use a calibrated promoted baseline rather than simply inheriting recent Championship performance.

A historical Championship → Premier League calibration dataset was built using:

```text
30 promoted clubs
10 promotion transitions
```

The analysis found weak predictive relationships between Championship performance and performance during the following Premier League season.

Therefore, the model does **not** apply a direct transformation such as:

```text
Championship PPG × conversion factor
```

Instead, the promoted baseline represents the typical historical post-promotion Season Strength.

The adopted value is:

```text
PROMOTED_BASELINE_STRENGTH = 0.1537
```

This corresponds to the **median historical post-promotion Season Strength** in the calibration sample.

The median was selected because it:

- is robust to unusually successful promoted teams;
- better represents the typical promoted-club outcome;
- produced lower absolute error than the mean baseline in the calibration sample.

### Promotion Status vs Recent Premier League History

A promoted club may still have Premier League seasons inside the historical window.

For example, a club returning shortly after relegation may possess a valid `historical_strength`.

Historical calibration was therefore used to test whether recent Premier League history should override promotion status.

The result supported the opposite rule:

> **For promoted clubs, competitive status dominates recent Premier League historical strength.**

Therefore:

```text
status == promoted
        ↓
PROMOTED_BASELINE_STRENGTH
```

even when recent Premier League history exists.

Historical information is preserved as metadata rather than discarded.

---

# 📐 Ranking Zero Rules

The current Initial Strength methodology follows these principles:

- no subjective club-size bonuses;
- no title or prestige bonuses;
- no arbitrary promoted-team penalties;
- returning clubs use historical Premier League strength;
- promoted clubs use the empirically calibrated promoted baseline;
- missing historical seasons are not zero;
- historical weights are renormalized when necessary;
- Season Strength normalization occurs separately within each season;
- equal strengths share the same competitive rank;
- alphabetical order may be used only for deterministic display ordering.

The objective is to keep Ranking Zero:

```text
Transparent
Reproducible
Data-driven
Interpretable
```

---

# 🔄 BTS Current Pipeline

The Ranking Zero workflow is centralized by `InitialStrengthPipelineService`.

```text
Historical PL Standings
        │
        ▼
SeasonStrengthService
(normalization per season)
        │
        ▼
HistoricalStrengthService
(weighted recent history)
        │
        ├────────────────────┐
        │                    │
        ▼                    ▼
Current Team Profiles   Promotion Calibration
        │                    │
        └──────────┬─────────┘
                   ▼
        InitialStrengthService
                   │
                   ▼
          Tie-aware Ranking
                   │
                   ▼
     InitialStrengthOutputService
                   │
                   ▼
PL_2026_initial_strength.csv
```

Main services:

```text
src/current/services/

historical_standings_service.py
historical_match_table_service.py
season_strength_service.py
historical_strength_service.py
initial_strength_dataset_service.py
promotion_calibration_service.py
promotion_strength_calibration_service.py
promoted_strength_service.py
initial_strength_service.py
initial_strength_pipeline_service.py
initial_strength_output_service.py
team_identity_service.py
```

---

# 📊 Premier League 2026/27 — Initial Strength

The current Ranking Zero output begins with:

| Rank | Club | Initial Strength |
|---:|---|---:|
| 1 | Arsenal | 0.9576 |
| 2 | Manchester City | 0.9039 |
| 3 | Liverpool | 0.7813 |
| 4 | Aston Villa | 0.6829 |
| 5 | Manchester United | 0.6259 |
| 6 | Chelsea | 0.6154 |
| 7 | Newcastle United | 0.5744 |
| 8 | Bournemouth | 0.5539 |
| 9 | Brighton & Hove Albion | 0.5481 |
| 10 | Brentford | 0.5108 |
| 11 | Fulham | 0.4992 |
| 12 | Sunderland | 0.4952 |
| 13 | Nottingham Forest | 0.4709 |
| 14 | Everton | 0.4633 |
| 15 | Crystal Palace | 0.4528 |
| 16 | Tottenham Hotspur | 0.4229 |
| 17 | Leeds United | 0.4115 |
| 18 | Coventry City | 0.1537 |
| 18 | Hull City | 0.1537 |
| 18 | Ipswich Town | 0.1537 |

The three promoted clubs share rank 18 because equal strength values receive the same competitive rank.

Ipswich retains its recent Premier League historical information as metadata, but its Initial Strength follows the promoted-club rule.

---

# 🌐 BTS Current Data Sources

The current layer is designed around free and reproducible sources.

## football-data.org

Used for current competition metadata, teams and standings.

Client:

```text
src/current/clients/football_data_client.py
```

## football-data.co.uk

Used for historical match CSV datasets.

Client:

```text
src/current/clients/football_data_uk_client.py
```

## Historical Fallback

A fallback client is available for historical Premier League datasets when the primary historical source is unavailable.

```text
src/current/clients/historical_pl_fallback_client.py
```

---

# 🧠 Football Performance Model

The broader project is built around the **Football Performance Model (FPM)**.

The official definition adopted by the model is:

> Playing well means fulfilling the fundamental competencies of the game, executing different situations with quality, precision, cohesion and consistency, without excessive performance oscillations throughout the match.

The FPM evaluates football through two complementary perspectives.

### Competencies

Competencies describe **what the team does**.

Current conceptual competencies include:

- Build-up
- Progression
- Creation
- Finishing
- Defense
- Control

### Attributes

Attributes describe **how the team performs those actions**.

Examples include:

- Precision
- Quality
- Organization
- Cohesion
- Consistency
- Efficiency
- Robustness
- Intensity
- Relation

---

# 🏗️ Engine Architecture

The analytical engine follows this conceptual architecture:

```text
Match Data
     │
     ▼
Canonical Match Statistics
     │
     ▼
Football Performance Model
     │
     ▼
Football Knowledge Base
     │
     ▼
Indicator Engine
     │
     ▼
Competency Scores
     │
     ▼
Beyond Score Index
     │
     ▼
Beyond Score Ranking
```

The most important architectural principle is:

> **The code should execute football knowledge, not contain football knowledge.**

Football concepts are stored declaratively inside the **Football Knowledge Base (FKB)**.

Execution engines remain generic.

---

# 🧠 Football Knowledge Base

The **Football Knowledge Base** is the structured representation of football knowledge used by the analytical engine.

It stores definitions for:

```text
Competencies
Indicators
Evidences
Statistics
Attributes
Relationships
Rules
```

Knowledge is represented primarily through YAML definitions and converted into immutable Python domain objects.

Example:

```text
Creation
   │
   ├── Chance Quality
   │      │
   │      └── Accumulated Goal Threat
   │                │
   │                └── Expected Goals
   │
   └── Offensive Volume
          │
          ├── Shot Volume
          │      └── Total Shots
          │
          └── Shot Accuracy Pressure
                 └── Shots on Target
```

This architecture allows new football knowledge to be introduced without adding indicator-specific logic to the execution engine.

---

# ⚙️ FKB Runtime Pipeline

```text
YAML Definitions
      │
      ▼
KnowledgeLoader
      │
      ▼
DomainObjectFactory
      │
      ▼
Domain Objects
      │
      ▼
KnowledgeValidator
      │
      ▼
KnowledgeRegistry
      │
      ▼
IndicatorEngine
```

The runtime Registry is read-only and contains only validated knowledge.

---

# 📊 Current Indicators

## Chance Quality

Evaluates the accumulated danger of the scoring opportunities created by a team.

Current primary evidence:

```text
Expected Goals
      ↓
Accumulated Goal Threat
      ↓
Chance Quality
```

Shot selection is intentionally excluded from this indicator.

---

## Offensive Volume

Evaluates the team's ability to repeatedly generate shooting opportunities.

Current experimental structure:

```text
Total Shots
      ↓
Shot Volume

Shots on Target
      ↓
Shot Accuracy Pressure
```

The conceptual composition of this indicator is still being reviewed to avoid mixing offensive volume with finishing precision.

---

# 🔬 Indicator Engine

The `IndicatorEngine` executes indicator definitions generically.

It does not contain logic such as:

```python
if indicator == "chance_quality":
    ...
```

Instead:

```text
Indicator Definition
        ↓
Evidence Definition
        ↓
Statistics
        ↓
Transformation
        ↓
Normalization
        ↓
Aggregation
        ↓
Indicator Score
```

This allows multiple indicators to use the same execution engine.

---

# 🧪 Testing

The project currently has:

```text
95 passing tests
```

The automated suite now covers both the original analytical engine and BTS Current.

Current coverage includes:

- API clients and services;
- historical standings construction;
- historical match-table reconstruction;
- team identity normalization;
- Season Strength normalization;
- Historical Strength weighting;
- promotion calibration;
- promoted baseline calibration;
- Initial Strength rules;
- Initial Strength orchestration;
- tie-aware ranking;
- CSV output;
- Football Knowledge Base loading;
- domain object construction;
- reference validation;
- Knowledge Registry;
- Registry immutability;
- Indicator Engine;
- Chance Quality;
- Offensive Volume;
- integration pipelines.

Run the complete suite with:

```bash
python -m pytest
```

Current validated environment:

```text
Python 3.13.1
pytest 9.1.1
95 passed
```

---

# 📂 Project Structure

```text
beyond-the-score-engine/

├── api/
│
├── src/
│   ├── api/
│   │
│   ├── current/
│   │   ├── clients/
│   │   │   ├── football_data_client.py
│   │   │   ├── football_data_uk_client.py
│   │   │   └── historical_pl_fallback_client.py
│   │   │
│   │   └── services/
│   │       ├── historical_match_table_service.py
│   │       ├── historical_standings_service.py
│   │       ├── historical_strength_service.py
│   │       ├── initial_strength_dataset_service.py
│   │       ├── initial_strength_output_service.py
│   │       ├── initial_strength_pipeline_service.py
│   │       ├── initial_strength_service.py
│   │       ├── promoted_strength_service.py
│   │       ├── promotion_calibration_service.py
│   │       ├── promotion_strength_calibration_service.py
│   │       ├── season_strength_service.py
│   │       └── team_identity_service.py
│   │
│   ├── domain/
│   │   └── models/
│   │
│   ├── engines/
│   ├── knowledge/
│   └── knowledge_base/
│
├── data/
│   ├── current/
│   │   └── processed/
│   │       ├── initial_strength/
│   │       ├── promotion_calibration/
│   │       └── standings/
│   │
│   ├── raw/
│   ├── processed/
│   ├── analysis/
│   └── exports/
│
├── docs/
├── rankings/
├── reports/
├── scripts/
│
└── tests/
    ├── current/
    ├── engines/
    ├── integration/
    └── knowledge_base/
```

---

# 📚 Documentation

Important documents include:

```text
docs/

VISION.md
architecture.md
football_performance_model.md
football_knowledge_base.md
domain_model.md
indicator_specification.md
BSI_ARCHITECTURE.md
DATA_COVERAGE.md
```

The documentation follows the conceptual hierarchy:

```text
Vision
   ↓
Football Performance Model
   ↓
Domain Model
   ↓
Football Knowledge Base
   ↓
Indicator Specifications
   ↓
Execution Engines
   ↓
BSI
   ↓
BSR
```

---

# 🗺️ Development Roadmap

## ✅ Sprint 1 — Genesis

- Project structure
- Documentation foundation
- Initial architecture

## ✅ Sprint 2 — Core API Layer

- FootballAPI abstraction
- Service layer
- API wrapper

## ✅ Sprint 3 — Data Foundation

- Fixture pipeline
- CSV datasets
- Team statistics

## ✅ Sprint 4 — Feature Engineering

- TeamStatisticsService
- MatchFeaturesService
- RankingService
- Derived metrics

## ✅ Sprint 4.5 — API Coverage Audit

- StatisticsService
- MatchStatistics
- CoverageReport
- APICoverageAudit
- DATA_COVERAGE.md

## 🚧 Sprint 5 — Football Performance Model

- Football Performance Model
- Football Knowledge Base
- Domain Model
- Indicator Engine
- Competency evaluation
- Chance Quality
- Offensive Volume
- Real match integration
- BSI evolution

## ✅ BTS Current — Ranking Zero v1

Completed:

- historical Premier League standings pipeline;
- Championship → Premier League promotion calibration;
- Season Strength;
- Historical Strength;
- promoted baseline calibration;
- current-team profile construction;
- Initial Strength rules;
- centralized Initial Strength pipeline;
- tie-aware ranking;
- reproducible CSV output;
- Premier League 2026/27 Ranking Zero;
- automated test coverage.

## 🚧 Next — Current Ranking

The next BTS Current milestone is to transform Ranking Zero into a dynamic current-season ranking.

Conceptually:

```text
Ranking Zero
      │
      ▼
Current-season Match Data
      │
      ▼
Round Evidence
      │
      ▼
Current Strength
      │
      ▼
Current Ranking
      │
      ▼
Explainable Evolution Over Time
```

Ranking Zero will serve as the initial prior.

As real 2026/27 evidence accumulates, the ranking should progressively depend more on current performance and less on pre-season historical strength.

---

# 🏆 Round Evaluation

Beyond the Score is designed to support incomplete rounds.

Postponed fixtures are **not treated as zero-performance matches**.

Instead:

```text
Fixture postponed
      ↓
NOT_EVALUATED
```

A round may therefore exist as:

```text
PARTIAL
```

until all scheduled matches have been played.

Season-level rankings must account for the number of evaluated matches to avoid penalizing teams with postponed fixtures.

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/paulo050999/beyond-the-score-engine.git
```

Enter the project:

```bash
cd beyond-the-score-engine
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the BTS Current environment:

```env
FOOTBALL_DATA_API_KEY=YOUR_API_KEY
```

Run the tests:

```bash
python -m pytest
```

Generate and inspect the Premier League 2026/27 Initial Strength ranking:

```bash
python inspect_initial_strength.py
```

The resulting CSV is written to:

```text
data/current/processed/initial_strength/PL_2026_initial_strength.csv
```

---

# 🎯 Project Goals

Beyond the Score aims to evolve into a complete football intelligence platform capable of supporting:

- match performance evaluation;
- pre-season / Initial Strength rankings;
- current-season rankings;
- round rankings;
- season rankings;
- explainable football indicators;
- tactical-neutral comparisons;
- historical analysis;
- interactive dashboards;
- predictive modelling.

The project prioritizes:

```text
Interpretability
Consistency
Modularity
Reproducibility
Data availability
Football meaning
```

---

# 🤝 Contributing

Contributions, discussions and suggestions are welcome.

The project is under active development and several parts of the Football Performance Model remain experimental.

---

# 📄 License

This project is licensed under the MIT License.

---

<div align="center">

## ⚽ Beyond the Score

**BTS Current:** Ranking Zero v1 ✅

**Next milestone:** Current Ranking 🚧

**Tests:** 95 passing

*"Football is more than the final score."*

</div>
