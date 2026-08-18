# ⚽ Beyond the Score

<div align="center">

**Football performance beyond the final score.**

*A data-driven football analytics engine designed to transform match statistics into interpretable performance knowledge.*

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Active-success)
![Sprint](https://img.shields.io/badge/Sprint-5-orange)
![Tests](https://img.shields.io/badge/Tests-41%20Passing-success)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

# 📖 About

**Beyond the Score** is an open-source football analytics project focused on answering a simple question:

> **How well did a team actually play, regardless of the final result?**

Traditional football analysis often starts from goals, points and match outcomes.

Beyond the Score takes a different approach.

The project models football performance as a set of fundamental competencies supported by observable statistical evidence.

Its central principle is:

> **Performance ≠ Result.**

A team can win without performing well.

A team can lose while displaying strong underlying performance.

Beyond the Score aims to capture that distinction through a transparent, multidimensional and interpretable analytical model.

---

# 🧠 Football Performance Model

The project is built around the **Football Performance Model (FPM)**.

The official definition adopted by the model is:

> Playing well means fulfilling the fundamental competencies of the game, executing different situations with quality, precision, cohesion and consistency, without excessive performance oscillations throughout the match.

The FPM evaluates football through two complementary perspectives.

### Competencies

Competencies describe **what the team does**.

Current conceptual competencies include:

* Build-up
* Progression
* Creation
* Finishing
* Defense
* Control

### Attributes

Attributes describe **how the team performs those actions**.

Examples include:

* Precision
* Quality
* Organization
* Cohesion
* Consistency
* Efficiency
* Robustness
* Intensity
* Relation

---

# 🏗️ Architecture

Beyond the Score currently follows this analytical architecture:

```text
API-Football
     │
     ▼
Data Collection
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

The current Football Knowledge Base infrastructure follows:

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
41 passing tests
```

The automated suite covers:

* API services
* statistics services
* Football Knowledge Base loading
* domain object construction
* reference validation
* Knowledge Registry
* Registry immutability
* Indicator Engine
* Chance Quality
* Offensive Volume
* integration pipelines

Run the complete suite with:

```bash
python -m pytest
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
│   ├── domain/
│   │   └── models/
│   │
│   ├── engines/
│   │   ├── indicator_engine.py
│   │   ├── match_statistics_adapter.py
│   │   └── rules.py
│   │
│   ├── knowledge/
│   │   ├── attributes/
│   │   ├── competencies/
│   │   ├── evidences/
│   │   ├── indicators/
│   │   └── statistics/
│   │
│   └── knowledge_base/
│       ├── builder.py
│       ├── factory.py
│       ├── loader.py
│       ├── registry.py
│       └── validator.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── analysis/
│   └── exports/
│
├── docs/
├── rankings/
├── reports/
└── tests/
```

---

# 📚 Documentation

The project contains extensive architectural documentation.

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

* Project structure
* Documentation foundation
* Initial architecture

## ✅ Sprint 2 — Core API Layer

* FootballAPI abstraction
* Service layer
* API wrapper

## ✅ Sprint 3 — Data Foundation

* Fixture pipeline
* CSV datasets
* Team statistics

## ✅ Sprint 4 — Feature Engineering

* TeamStatisticsService
* MatchFeaturesService
* RankingService
* Derived metrics

## ✅ Sprint 4.5 — API Coverage Audit

* StatisticsService
* MatchStatistics
* CoverageReport
* APICoverageAudit
* DATA_COVERAGE.md

## 🚧 Sprint 5 — Football Performance Model

Current focus:

* Football Performance Model
* Football Knowledge Base
* Domain Model
* Indicator Engine
* Competency evaluation
* Chance Quality
* Offensive Volume
* Real match integration
* BSI evolution

## ⏳ Next — MVP Race

Immediate objective:

```text
Real match data
      ↓
Indicators
      ↓
Competencies
      ↓
BSI
      ↓
Round Rankings
      ↓
Public Web Interface
```

The goal is to support current European competitions with round-by-round performance evaluation.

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

Configure the environment:

```env
API_KEY=your_api_football_key
```

Run the tests:

```bash
python -m pytest
```

---

# 🎯 Project Goals

Beyond the Score aims to evolve into a complete football intelligence platform capable of supporting:

* match performance evaluation;
* round rankings;
* season rankings;
* explainable football indicators;
* tactical-neutral comparisons;
* historical analysis;
* interactive dashboards;
* predictive modelling.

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

**Current Sprint:** Football Performance Model

**Status:** 🚧 Active Development

**Tests:** 41 passing

*"Football is more than the final score."*

</div>
