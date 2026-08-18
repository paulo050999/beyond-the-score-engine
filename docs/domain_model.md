Domain Model
Purpose

The Domain Model defines the conceptual structure of the Football Knowledge Base (FKB).

Rather than describing implementation details, this document specifies the domain objects that represent football knowledge and how they relate to each other.

Its primary goal is to separate football knowledge from software implementation, allowing the analytical model to evolve without requiring changes to the execution engine.

This document represents the conceptual foundation of the Football Performance Model (FPM).

Design Philosophy

The Football Knowledge Base is based on a simple principle:

Software should execute football knowledge, not contain football knowledge.

Every football-specific concept—such as competencies, indicators, evidences, statistics, attributes and relationships—must exist as explicit domain objects.

The execution engine should operate generically over these objects, avoiding hardcoded rules or indicator-specific logic.

This separation provides:

extensibility;
interpretability;
maintainability;
scientific reproducibility;
easier validation.
Domain Overview

The Football Knowledge Base is organized around a small number of core concepts.

Football Performance Model
            │
            ▼
Football Knowledge Base
            │
            ├── Competencies
            ├── Indicators
            ├── Evidences
            ├── Statistics
            ├── Attributes
            ├── Relationships
            └── Rules

Each object has a single responsibility within the model.

Together they describe how football performance should be interpreted from match data.

Core Domain Objects
FootballPerformanceModel

The Football Performance Model represents the complete theoretical framework used to evaluate football performance.

It defines:

the available competencies;
the available indicators;
the supported attributes;
the relationships among concepts;
model assumptions;
model version.

It is the highest abstraction level of the analytical architecture.

The model itself performs no calculations.

Its role is purely conceptual.

Competency

A Competency represents a fundamental ability that a football team must perform during a match.

Examples include:

Build-up
Progression
Chance Creation
Finishing
Defensive Organization
Game Control

A competency answers the question:

What is the team trying to accomplish?

Competencies are not directly calculated.

Instead, they emerge from the combination of multiple indicators.

Indicator

An Indicator measures one observable aspect of a competency.

Indicators constitute the fundamental computational units of the analytical model.

Each indicator contains:

definition;
competency association;
evidences;
required statistics;
normalization strategy;
aggregation strategy;
output range;
limitations.

An indicator never accesses raw API data directly.

Instead, it evaluates evidences constructed from available statistics.

Evidence

Evidence represents the interpretation of one or more statistics within a football context.

Statistics alone have no tactical meaning.

Evidence transforms raw numerical observations into analytical signals.

For example:

Statistic:

Expected Goals = 2.1

Evidence:

The team consistently generated dangerous scoring opportunities.

Multiple indicators may reuse the same evidence.

Likewise, a single statistic may support several independent evidences.

Evidence is therefore the bridge between data and football interpretation.

Statistic

A Statistic is a measurable variable obtained from an external data source.

Examples include:

Expected Goals
Total Shots
Possession
Progressive Passes
Successful Tackles

Statistics contain no tactical interpretation.

They simply describe observable events.

The same statistic may contribute positively, negatively or neutrally depending on the indicator being evaluated.

Attribute

Attributes describe how a competency is executed.

Unlike competencies, attributes are transversal across the entire model.

Examples include:

Precision
Quality
Organization
Cohesion
Consistency
Efficiency
Robustness
Intensity

Attributes provide qualitative interpretation for indicator outputs.

One indicator may express multiple attributes simultaneously.

Relationship

Relationships define semantic connections among domain objects.

Examples include:

Indicator belongs to Competency.
Indicator expresses Attribute.
Evidence depends on Statistic.
Statistic supports Evidence.

Relationships are explicitly represented instead of being implicitly encoded within software logic.

This improves explainability while simplifying future model evolution.

Domain Relationships

The conceptual hierarchy of the Football Knowledge Base can be summarized as follows.

Competency
      │
      ├───────────────┐
      ▼               │
 Indicator            │
      │               │
      ├────────► Evidence
      │               │
      │               ▼
      │          Statistic
      │
      ├────────► Attribute
      │
      └────────► Rules

Each level introduces additional semantic meaning while remaining independent from implementation details.

Knowledge vs Execution

One of the fundamental architectural principles of Beyond the Score is the separation between declarative knowledge and computational execution.

The Football Knowledge Base declares what football concepts mean.

The execution engine decides how those concepts are evaluated.

This distinction ensures that tactical knowledge evolves independently from software implementation.

For example, adding a new indicator should require only changes to the knowledge base rather than modifications to the engine itself.

Domain Responsibilities
Object	Responsibility
FootballPerformanceModel	Defines the theoretical framework
Competency	Represents fundamental football abilities
Indicator	Measures one aspect of a competency
Evidence	Interprets statistics within football context
Statistic	Represents measurable match data
Attribute	Describes execution quality
Relationship	Connects domain concepts
Rules	Define evaluation behavior
Design Principles

The Domain Model follows several architectural principles.

Single Responsibility

Each object represents exactly one football concept.

Explicit Knowledge

Football assumptions should never be hidden inside algorithms.

Every assumption should exist as structured knowledge.

Reusability

Indicators should reuse evidences.

Evidences should reuse statistics.

Competencies should reuse indicators.

This hierarchical reuse minimizes duplication while improving consistency.

Interpretability

Every computed score must be explainable.

It should always be possible to identify:

which statistics were used;
which evidences were generated;
which indicators contributed;
which competency was evaluated.

Interpretability is considered a first-class design requirement.

Extensibility

The model must allow new:

competitions;
data providers;
indicators;
competencies;
attributes;
analytical models.

without requiring architectural redesign.

Scope

The Domain Model intentionally excludes implementation details.

It does not specify:

programming language;
database schema;
serialization format;
API integration;
execution algorithms;
persistence strategy.

Those responsibilities belong to other architectural layers.

# Domain Object Lifecycle

## Purpose

The Domain Object Lifecycle describes how raw football data is progressively transformed into meaningful performance evaluations within the Football Performance Model (FPM).

Rather than performing all calculations directly from raw statistics, the model follows a layered approach in which each domain object adds semantic meaning to the information it receives.

This process ensures that every performance score can be fully interpreted, explained and traced back to its original statistical evidence.

---

## Lifecycle Overview

The complete analytical pipeline is illustrated below.

```text
Raw API Statistics
        │
        ▼
Statistic
        │
        ▼
Evidence
        │
        ▼
Indicator
        │
        ▼
Competency
        │
        ▼
Competency Score
        │
        ▼
BSI
        │
        ▼
BSR
```

Each layer has a specific responsibility and progressively enriches the data with football knowledge.

---

## Step 1 — Raw API Statistics

The lifecycle begins with raw match data obtained from external providers.

These data sources contain factual observations about what happened during the match, such as:

- Expected Goals (xG)
- Total Shots
- Shots on Target
- Possession
- Passes Completed
- Corners
- Fouls
- Tackles
- Saves

At this stage, the data has no tactical interpretation.

It simply represents recorded events.

---

## Step 2 — Statistic

The Statistic object standardizes raw observations.

Its responsibilities include:

- assigning a canonical name;
- defining the measurement unit;
- identifying the data provider;
- describing availability;
- exposing metadata;
- abstracting differences between APIs.

Statistics do not express whether a value is good or bad.

They simply represent measurable football events.

Example:

Statistic:

Expected Goals = 2.14

No tactical conclusion is drawn yet.

---

## Step 3 — Evidence

Evidence is the first layer that introduces football interpretation.

Instead of treating statistics as isolated numbers, the model interprets them as signals of football behavior.

For example:

Statistic:

Expected Goals = 2.14

Evidence:

"The team consistently generated dangerous scoring opportunities."

Another example:

Statistic:

Pass Accuracy = 91%

Evidence:

"The team maintained precise ball circulation."

Evidence transforms numerical observations into meaningful football information.

Importantly, multiple evidences may originate from the same statistic, depending on the analytical context.

---

## Step 4 — Indicator

Indicators combine one or more evidences to evaluate a specific aspect of football performance.

Each indicator represents one observable dimension of a competency.

Examples include:

- Offensive Volume
- Chance Quality
- Shot Selection
- Defensive Compactness
- Ball Progression Efficiency

Indicators define:

- which evidences are required;
- how they should be combined;
- normalization strategies;
- aggregation methods;
- score interpretation.

The output of an indicator is a standardized performance score.

---

## Step 5 — Competency

Competencies aggregate multiple indicators that evaluate the same football ability.

Examples:

Build-up

may combine:

- Pass Progression
- Build-up Stability
- Ball Retention

Chance Creation

may combine:

- Offensive Volume
- Chance Quality
- Final Third Presence

Each competency represents a complete football capability rather than an isolated metric.

Its output is the Competency Score.

---

## Step 6 — Competency Score

A Competency Score summarizes the team's performance within a specific football competency.

Each score is calculated by combining all indicators associated with that competency according to predefined aggregation rules.

The Competency Score becomes the primary building block of higher-level evaluations.

Examples:

- Build-up Score
- Progression Score
- Creation Score
- Finishing Score
- Defensive Score
- Control Score

These scores remain individually interpretable.

---

## Step 7 — Beyond Score Index (BSI)

The Beyond Score Index integrates all Competency Scores into a single multidimensional performance assessment.

Unlike traditional rankings based solely on results, the BSI evaluates how well a team performed across the fundamental competencies of football.

The BSI therefore represents:

- overall football quality;
- multidimensional performance;
- tactical neutrality;
- explainable evaluation.

The BSI is not intended to replace individual competencies.

Instead, it summarizes them.

---

## Step 8 — Beyond Score Ranking (BSR)

The Beyond Score Ranking applies the BSI to compare teams over a competition or season.

Rather than evaluating isolated matches, the BSR analyzes long-term performance consistency.

Its outputs include:

- team rankings;
- historical evolution;
- comparative analyses;
- competition-wide benchmarking.

The BSR is therefore the highest abstraction level of the Football Performance Model.

---

## Traceability

One of the fundamental principles of the Football Performance Model is complete traceability.

Every value produced by the model must be explainable.

For any Competency Score, BSI or BSR result, it should always be possible to identify:

- which indicators contributed;
- which evidences were generated;
- which statistics supported those evidences;
- which raw observations originated the analysis.

This guarantees full interpretability and scientific transparency.

---

## Layer Responsibilities

| Layer | Responsibility |
|---------|----------------|
| Raw API Statistics | Collect factual match events |
| Statistic | Standardize measurable variables |
| Evidence | Interpret statistics as football signals |
| Indicator | Evaluate one observable performance dimension |
| Competency | Aggregate indicators into football abilities |
| Competency Score | Represent performance in one competency |
| BSI | Produce an overall multidimensional evaluation |
| BSR | Compare teams across competitions and seasons |

---

## Design Rationale

The layered lifecycle adopted by Beyond the Score intentionally separates football knowledge from computational execution.

Each domain object contributes a single semantic transformation, allowing the model to remain:

- modular;
- interpretable;
- extensible;
- reusable;
- scientifically consistent.

This architecture ensures that future indicators, competencies or analytical models can be introduced without modifying the overall execution pipeline.

The result is a system where raw statistical observations are progressively transformed into structured football knowledge, providing transparent and explainable performance evaluations at every level of the analytical model.

Future Evolution

The Domain Model is expected to evolve as the Football Performance Model matures.

Potential future extensions include:

contextual indicators;
temporal indicators;
opponent-adjusted evidences;
possession-state modelling;
player-level competencies;
tactical phase modelling;
uncertainty estimation.

The object hierarchy presented here is designed to accommodate these future developments while preserving conceptual consistency.

Conclusion

The Domain Model establishes the conceptual vocabulary of Beyond the Score.

Instead of embedding football knowledge within software logic, the project represents football as an explicit network of interconnected domain objects.

This approach transforms the Football Knowledge Base into the central source of truth for the analytical model, allowing the execution engine to remain generic, extensible and fully interpretable.