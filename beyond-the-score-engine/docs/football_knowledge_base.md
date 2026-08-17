# Football Knowledge Base

# Football Knowledge Base

## Table of Contents



## Purpose

The Football Knowledge Base, referred to as FKB, is the structured representation of the football knowledge defined by the Football Performance Model.

Its purpose is to transform theoretical concepts—such as competencies, indicators, evidences, statistics, attributes and relationships—into a declarative structure that can be consumed by software.

The FKB acts as the central source of truth for the analytical model.

It defines what the system knows about football, while the execution engines remain responsible only for processing that knowledge.

---

## Core Principle

The Football Knowledge Base follows a fundamental architectural principle:

> The code should execute football knowledge, not contain football knowledge.

Football-specific assumptions must not be hidden inside classes, conditional statements or calculation functions.

Instead, they must be explicitly represented within the knowledge base.

This includes:

* which competencies exist;
* which indicators belong to each competency;
* which statistics support each indicator;
* how statistics are interpreted as evidence;
* which attributes are expressed by each indicator;
* which normalization and aggregation rules apply;
* which limitations and availability constraints exist.

The execution layer should remain generic.

It should read, validate and execute definitions stored in the FKB without requiring indicator-specific logic.

---

## Architectural Role

The Football Knowledge Base exists between the conceptual model and the execution layer.

```text
Football Performance Model
            │
            │ Defines the theory
            ▼
Football Knowledge Base
            │
            │ Represents the knowledge
            ▼
Indicator Engine
            │
            │ Executes the knowledge
            ▼
Competency Scores
            │
            ▼
BSI
            │
            ▼
BSR
```

Each layer has a distinct responsibility.

The Football Performance Model defines how football performance should be understood.

The Football Knowledge Base expresses that understanding through structured and machine-readable definitions.

The Indicator Engine consumes those definitions and applies them to match data.

---

## Problem Statement

Without a dedicated knowledge base, football-specific logic tends to become embedded directly in the source code.

For example:

```python
if indicator == "chance_quality":
    score = normalize(expected_goals)
```

This approach creates several problems:

* football knowledge becomes coupled to implementation;
* every new indicator requires changes to the engine;
* assumptions become difficult to identify;
* validation becomes fragmented;
* reuse becomes limited;
* interpretability is reduced;
* model evolution becomes risky.

The FKB solves this problem by moving football knowledge into declarative definitions.

The same indicator should instead be represented as structured knowledge:

```yaml
id: chance_quality
name: Chance Quality
competency: creation

evidences:
  - id: accumulated_goal_threat
    statistic: expected_goals
    direction: positive
    role: primary

attributes:
  - quality

output:
  minimum: 0
  maximum: 100
```

The execution engine no longer needs to know what Chance Quality means.

It only needs to know how to process a valid indicator definition.

---

## Knowledge Base Responsibilities

The Football Knowledge Base is responsible for:

* registering domain concepts;
* assigning canonical identifiers;
* defining relationships;
* storing football interpretations;
* declaring calculation rules;
* documenting assumptions;
* exposing data requirements;
* representing limitations;
* controlling model versions;
* supporting validation;
* enabling traceability.

The FKB is not responsible for:

* retrieving data from external APIs;
* storing raw match data;
* executing calculations;
* generating final rankings;
* presenting analytical results;
* managing user interfaces.

These responsibilities belong to other layers of the system.

---

## Knowledge Categories

The Football Knowledge Base is organized into seven primary knowledge categories.

### Competencies

Competencies represent the fundamental abilities performed by a football team.

Examples include:

* Build-up
* Progression
* Creation
* Finishing
* Defense
* Control

They answer:

> What does the team do?

---

### Indicators

Indicators represent observable dimensions of a competency.

Examples include:

* Offensive Volume
* Chance Quality
* Shot Selection
* Progression Efficiency
* Defensive Resistance

Indicators are the main analytical units consumed by the Indicator Engine.

---

### Evidences

Evidences represent football interpretations derived from statistics.

They explain why a statistic is relevant to a specific indicator.

Evidence connects numerical observations to football meaning.

---

### Statistics

Statistics represent measurable variables available from data providers.

Examples include:

* expected goals;
* total shots;
* shots on target;
* possession;
* passes completed;
* tackles;
* saves.

Statistics contain no tactical meaning by themselves.

---

### Attributes

Attributes describe how competencies are executed.

Examples include:

* precision;
* quality;
* organization;
* cohesion;
* consistency;
* efficiency;
* robustness;
* intensity;
* relation.

Attributes are transversal and may be expressed by indicators belonging to different competencies.

---

### Relationships

Relationships explicitly connect domain objects.

Examples include:

* an indicator belongs to a competency;
* an indicator expresses an attribute;
* an evidence depends on a statistic;
* a statistic supports multiple evidences;
* a rule constrains an indicator.

---

### Rules

Rules define how knowledge should be evaluated.

Examples include:

* normalization rules;
* aggregation rules;
* availability rules;
* minimum data requirements;
* missing-data behavior;
* weighting rules.

Rules are declarative instructions consumed by execution engines.

---

## Source of Truth

The Football Knowledge Base is the authoritative source for football-specific knowledge within Beyond the Score.

No analytical concept should have multiple competing definitions across the codebase.

For example, the definition of Chance Quality must not exist simultaneously in:

* documentation;
* Python classes;
* service functions;
* configuration files;
* tests.

Instead, the canonical definition should exist in the FKB.

Other layers may reference or validate it, but they should not redefine it.

This principle prevents semantic drift and ensures that the analytical model remains consistent across the entire system.

---

## Declarative Knowledge

The FKB adopts a declarative approach.

A declarative definition describes what an analytical concept is, rather than hardcoding how a specific function should calculate it.

For example, an indicator definition may declare:

```yaml
id: offensive_volume
competency: creation

required_statistics:
  - total_shots
  - shots_on_target
  - corners

normalization:
  method: competition_percentile

aggregation:
  method: weighted_mean
```

The Indicator Engine interprets this definition and applies the corresponding operations.

This separation allows the analytical model to evolve independently from the execution logic.

---

## Initial Scope

The first version of the Football Knowledge Base will support:

* match-level team analysis;
* team competencies;
* indicator definitions;
* statistic definitions;
* evidence definitions;
* attribute associations;
* normalization rules;
* aggregation rules;
* availability rules;
* model versioning;
* validation of references.

The initial version will not yet support:

* player-level models;
* event-level tactical phases;
* real-time match interpretation;
* probabilistic uncertainty models;
* automatic indicator discovery;
* machine-generated football knowledge.

These capabilities may be introduced in future versions.

---

## Design Goals

The Football Knowledge Base must be:

### Explicit

All football assumptions must be visible and documented.

### Structured

Knowledge must follow consistent schemas and identifiers.

### Machine-readable

Definitions must be consumable by software.

### Human-readable

Football analysts and developers must be able to understand and review the knowledge.

### Validatable

Invalid references, missing fields and incompatible rules must be detected automatically.

### Versioned

Every change to football knowledge must be traceable.

### Extensible

New competencies, indicators and statistics must be added without redesigning the architecture.

### Interpretable

Every score produced by the system must be traceable to its knowledge definitions.

---

## Guiding Separation

The architecture follows this division:

```text
Football Performance Model
    Defines what football performance means.

Football Knowledge Base
    Stores how that meaning is represented.

Domain Model
    Defines the objects used to represent the knowledge.

Indicator Engine
    Executes indicator definitions.

Competency Engine
    Aggregates indicators into competencies.

BSI
    Synthesizes competency performance.

BSR
    Compares teams over time.
```

This separation is essential to preserve conceptual clarity.

The FPM should not contain storage details.

The FKB should not execute calculations.

The Domain Model should not contain indicator-specific knowledge.

The Indicator Engine should not define football concepts.

Each layer must remain focused on its own responsibility.


# Knowledge Architecture

## Purpose

The Knowledge Architecture defines how football knowledge is organized, stored, referenced, validated and consumed within the Football Knowledge Base.

Its purpose is to establish a clear separation between:

* domain contracts;
* declarative football knowledge;
* execution logic;
* validation mechanisms;
* external data mappings.

The architecture must allow the knowledge base to evolve without requiring indicator-specific changes to the execution engines.

---

## Architectural Approach

The Football Knowledge Base adopts a hybrid architecture composed of:

```text
Python Domain Models
        +
Declarative Knowledge Files
```

Python classes define the structure and behavioral contracts of the domain.

Declarative files store the actual football knowledge.

This division follows the principle:

> Code defines how knowledge must be structured.
> Knowledge files define what the system knows.

The domain layer determines which fields, types and relationships are valid.

The knowledge layer provides concrete definitions for competencies, indicators, evidences, statistics, attributes and rules.

---

## Architecture Overview

```text
Football Performance Model
            │
            ▼
Declarative Knowledge Files
            │
            ▼
Knowledge Loader
            │
            ▼
Schema and Domain Validation
            │
            ▼
Domain Objects
            │
            ▼
Knowledge Registry
            │
            ▼
Indicator and Competency Engines
---

## Architectural Layers

The Football Knowledge Base is divided into five main layers.

```text
Knowledge Definitions
        │
        ▼
Loading Layer
        │
        ▼
Validation Layer
        │
        ▼
Domain Representation
        │
        ▼
Registry and Query Layer
```

Each layer has a distinct responsibility.

---

## Knowledge Definitions Layer

The Knowledge Definitions Layer stores football-specific knowledge in declarative files.

It contains definitions for:

* competencies;
* indicators;
* evidences;
* statistics;
* attributes;
* relationships;
* rules;
* model metadata.

These files must remain human-readable and suitable for code review.

They should describe football concepts without including executable application logic.

Example:

```yaml
id: chance_quality
name: Chance Quality
version: 1.0.0
status: experimental

competency: creation

description: >
  Evaluates the accumulated danger of the scoring opportunities
  created by a team.

evidences:
  - accumulated_goal_threat

attributes:
  - quality

normalization:
  rule: competition_percentile

aggregation:
  rule: weighted_mean

output:
  minimum: 0
  maximum: 100
```

---

## Loading Layer

The Loading Layer reads declarative files and converts their serialized content into an intermediate representation.

Its responsibilities include:

* locating knowledge files;
* reading supported formats;
* parsing file content;
* preserving source metadata;
* reporting syntax errors;
* forwarding parsed definitions to validation.

The loader should not interpret football meaning.

It only reads and prepares the definitions.

Conceptually:

```python
raw_definition = loader.load("indicators/chance_quality.yaml")
```

At this point, the result is still untrusted input.

---

## Validation Layer

The Validation Layer verifies whether loaded definitions comply with the domain contracts and global knowledge rules.

Validation occurs before knowledge becomes available to the execution engines.

It includes:

### Structural Validation

Verifies that required fields exist and use the expected types.

Examples:

* `id` must be present;
* `competency` must be a string;
* `evidences` must be a collection;
* output boundaries must be numerical.

### Semantic Validation

Verifies whether the definition makes sense within the FKB.

Examples:

* referenced competencies must exist;
* referenced statistics must exist;
* referenced evidences must exist;
* weights must be valid;
* output ranges must be coherent;
* identifiers must be unique.

### Relationship Validation

Verifies connections between objects.

Examples:

* an indicator cannot reference an unknown competency;
* an evidence cannot reference an unknown statistic;
* an attribute association must use a registered attribute;
* circular dependencies must not exist where prohibited.

### Compatibility Validation

Verifies whether rules and objects can operate together.

Examples:

* a normalization rule must support the statistic type;
* an aggregation rule must accept the declared inputs;
* an indicator must meet its minimum data requirements.

Invalid definitions must never reach the execution layer.

---

## Domain Representation Layer

After validation, declarative definitions are converted into domain objects.

Examples include:

```text
CompetencyDefinition
IndicatorDefinition
EvidenceDefinition
StatisticDefinition
AttributeDefinition
RelationshipDefinition
NormalizationRule
AggregationRule
AvailabilityRule
```

These objects provide a stable internal representation independent of YAML, JSON or any future serialization format.

Conceptually:

```python
indicator = IndicatorDefinition(
    id="chance_quality",
    competency_id="creation",
    evidence_ids=["accumulated_goal_threat"],
    attribute_ids=["quality"],
)
```

The execution engines operate only on these validated objects.

---

## Registry and Query Layer

The Knowledge Registry is the primary access point to the Football Knowledge Base.

It stores validated domain objects and exposes them through a consistent query interface.

The registry is responsible for:

* indexing knowledge objects;
* resolving identifiers;
* exposing definitions;
* supporting dependency lookup;
* preventing duplicate registrations;
* providing model version information.

Example operations:

```python
registry.get_indicator("chance_quality")
registry.get_competency("creation")
registry.get_statistic("expected_goals")
registry.get_evidence("accumulated_goal_threat")
registry.list_indicators_by_competency("creation")
```

The engines should depend on the registry interface rather than on concrete file locations.

---

## Proposed Directory Structure

The initial FKB structure should be organized as follows:

```text
src/
├── domain/
│   ├── models/
│   │   ├── competency.py
│   │   ├── indicator.py
│   │   ├── evidence.py
│   │   ├── statistic.py
│   │   ├── attribute.py
│   │   ├── relationship.py
│   │   └── performance_model.py
│   │
│   ├── rules/
│   │   ├── normalization.py
│   │   ├── aggregation.py
│   │   └── availability.py
│   │
│   └── enums/
│       ├── contribution_direction.py
│       ├── knowledge_status.py
│       ├── statistic_type.py
│       └── relationship_type.py
│
├── knowledge/
│   ├── model.yaml
│   │
│   ├── competencies/
│   │   ├── build_up.yaml
│   │   ├── progression.yaml
│   │   ├── creation.yaml
│   │   ├── finishing.yaml
│   │   ├── defense.yaml
│   │   └── control.yaml
│   │
│   ├── indicators/
│   │   ├── offensive_volume.yaml
│   │   ├── chance_quality.yaml
│   │   └── shot_selection.yaml
│   │
│   ├── evidences/
│   │   ├── shot_generation.yaml
│   │   ├── accumulated_goal_threat.yaml
│   │   └── shot_location_quality.yaml
│   │
│   ├── statistics/
│   │   ├── expected_goals.yaml
│   │   ├── total_shots.yaml
│   │   └── shots_on_target.yaml
│   │
│   ├── attributes/
│   │   ├── precision.yaml
│   │   ├── quality.yaml
│   │   ├── consistency.yaml
│   │   └── efficiency.yaml
│   │
│   ├── relationships/
│   │   └── model_relationships.yaml
│   │
│   └── rules/
│       ├── normalization/
│       ├── aggregation/
│       └── availability/
│
├── knowledge_base/
│   ├── loader.py
│   ├── validator.py
│   ├── registry.py
│   ├── resolver.py
│   └── exceptions.py
│
└── engines/
    ├── indicator_engine.py
    └── competency_engine.py
```

This structure is conceptual and may evolve during implementation.

Its main purpose is to preserve separation between domain contracts, knowledge definitions and execution services.

---

## Canonical Identifiers

Every knowledge object must have a stable canonical identifier.

Examples:

```text
creation
chance_quality
expected_goals
accumulated_goal_threat
quality
competition_percentile
```

Canonical identifiers must:

* use lowercase letters;
* use snake case;
* remain stable over time;
* be unique within their object category;
* avoid provider-specific terminology;
* avoid display-oriented formatting.

Example:

```yaml
id: expected_goals
name: Expected Goals
```

The `id` is used internally.

The `name` is used for presentation and documentation.

Renaming the display name must not break internal references.

---

## Namespaces

Identifiers are unique within their respective knowledge categories.

The following references may coexist:

```text
competency: control
attribute: control
```

However, all references must include their semantic context.

For example:

```yaml
competency: control
```

or:

```yaml
attributes:
  - control
```

Internally, the registry may represent these identifiers using qualified names:

```text
competency:control
attribute:control
indicator:chance_quality
statistic:expected_goals
```

Qualified identifiers reduce ambiguity during validation, logging and debugging.

---

## References Between Knowledge Objects

Knowledge objects must reference one another by canonical identifier rather than by duplicating full definitions.

Example:

```yaml
id: chance_quality
competency: creation

evidences:
  - accumulated_goal_threat

attributes:
  - quality
```

The complete definition of `creation` belongs to the competencies collection.

The complete definition of `accumulated_goal_threat` belongs to the evidences collection.

This reference-based architecture prevents duplication and creates a connected knowledge graph.

---

## Embedded Definitions vs References

The FKB should prefer references for reusable domain concepts.

Reusable objects include:

* competencies;
* evidences;
* statistics;
* attributes;
* shared rules.

Indicator-specific configuration may remain embedded when it has no independent meaning outside that indicator.

Example:

```yaml
evidences:
  - id: accumulated_goal_threat
    weight: 1.0
    required: true
```

In this example, the evidence definition is referenced, while its indicator-specific weight is embedded in the indicator.

This distinction allows reuse without removing local configuration.

---

## Knowledge Dependency Resolution

Before an object becomes available in the registry, all its dependencies must be resolved.

For example, loading `chance_quality` may require:

```text
chance_quality
    │
    ├── competency: creation
    ├── evidence: accumulated_goal_threat
    │       └── statistic: expected_goals
    ├── attribute: quality
    ├── normalization rule: competition_percentile
    └── aggregation rule: weighted_mean
```

The resolver must verify that each referenced object exists and is compatible with its role.

If any dependency is missing, the indicator must be rejected.

---

## Loading Order

The knowledge base should follow a deterministic loading sequence.

```text
Model Metadata
      ↓
Statistics
      ↓
Attributes
      ↓
Competencies
      ↓
Rules
      ↓
Evidences
      ↓
Indicators
      ↓
Relationships
```

This order reflects the main dependency hierarchy.

Statistics and attributes are foundational objects.

Evidences depend primarily on statistics.

Indicators depend on competencies, evidences, attributes and rules.

Relationships are validated after the primary objects are available.

A future implementation may use dependency-aware loading instead of a fixed order, but the final result must remain deterministic.

---

## Knowledge File Granularity

The preferred initial approach is one primary object per file.

Example:

```text
indicators/
├── offensive_volume.yaml
├── chance_quality.yaml
└── shot_selection.yaml
```

Advantages include:

* simpler code review;
* clearer ownership;
* smaller change sets;
* easier version history;
* fewer merge conflicts;
* direct mapping between file and concept.

Collections may be used for small and stable objects when individual files would create unnecessary fragmentation.

---

## Serialization Format

YAML is the preferred initial format for football knowledge definitions.

It provides:

* good human readability;
* support for nested structures;
* concise syntax;
* compatibility with version control;
* straightforward conversion to Python objects.

JSON may be supported for generated artifacts, schemas or exports.

The internal domain architecture must not depend permanently on YAML.

Serialization is an infrastructure concern, not a domain concern.

---

## Python Responsibilities

Python code is responsible for:

* defining domain models;
* loading serialized knowledge;
* validating fields and references;
* resolving dependencies;
* exposing registry interfaces;
* executing generic rules;
* reporting errors.

Python code must not define:

* which indicator belongs to which competency;
* which statistics represent chance quality;
* which attribute an indicator expresses;
* football-specific weights;
* provider-specific analytical assumptions.

Those definitions belong to the FKB.

---

## Knowledge Integrity

The FKB must reject inconsistent or incomplete knowledge.

Examples of invalid states include:

* duplicate identifiers;
* references to unknown objects;
* indicators without competencies;
* evidences without statistics;
* invalid output ranges;
* negative weights where prohibited;
* aggregation rules without inputs;
* unavailable required statistics;
* circular indicator dependencies;
* conflicting canonical definitions.

Knowledge integrity must be checked automatically during application startup, testing or explicit validation commands.

---

## Knowledge Base Initialization

The expected initialization lifecycle is:

```text
Application Startup
        │
        ▼
Load Knowledge Files
        │
        ▼
Validate Schemas
        │
        ▼
Resolve References
        │
        ▼
Validate Semantic Integrity
        │
        ▼
Create Domain Objects
        │
        ▼
Populate Knowledge Registry
        │
        ▼
Expose Read-Only Knowledge
```

The FKB should become immutable after successful initialization during normal execution.

Any change should require rebuilding or reloading the registry.

This protects analytical consistency during a processing run.

---

## Read-Only Runtime Model

During runtime, the knowledge base should be treated as read-only.

The execution engines may query definitions but must not modify them.

For example, the Indicator Engine may request:

```python
indicator = registry.get_indicator("chance_quality")
```

It must not change:

* indicator weights;
* evidence associations;
* normalization rules;
* output ranges;
* competency membership.

Runtime-calculated values belong to evaluation objects, not to knowledge definitions.

---

## Knowledge and Evaluation Separation

The FKB stores definitions.

Evaluation objects store results.

For example:

```text
IndicatorDefinition
    Defines what Chance Quality means.

IndicatorEvaluation
    Stores the Chance Quality result for one team in one match.
```

These concepts must remain separate.

A knowledge definition is reusable and stable.

An evaluation is contextual and generated during execution.

---

## Provider Independence

The knowledge base should use canonical statistics rather than provider-specific fields.

Example:

```text
Canonical statistic:
expected_goals
```

Possible provider mappings:

```text
API-Football:
expected_goals

Provider B:
xg

Provider C:
expected_goals_total
```

Provider mappings should exist in an integration or mapping layer.

Indicators must reference only canonical statistics.

This prevents the FKB from becoming coupled to a single API.

---

## Initial Architectural Decision

The first implementation of the Football Knowledge Base will adopt:

```text
Declarative format: YAML

Domain contracts: Python classes

Runtime access: in-memory registry

Validation: startup and automated tests

Object references: canonical identifiers

File granularity: one primary concept per file

Runtime behavior: read-only
```

This approach provides sufficient structure for the first model version without introducing premature infrastructure complexity.

A database or graph database is not required at this stage.

The knowledge graph is conceptual and may be represented through files, objects and explicit references.

---

## Architectural Boundaries

The Football Knowledge Base must not become:

* a raw-data repository;
* a match database;
* an API client;
* a calculation engine;
* a results cache;
* a presentation layer;
* a collection of undocumented configuration files.

It is a structured and validated repository of football knowledge.

Its boundaries must remain explicit to preserve the separation between theory, knowledge, execution and data.

---

## Summary

The Knowledge Architecture defines a pipeline in which declarative football definitions are loaded, validated, transformed into domain objects and exposed through a centralized registry.

```text
YAML Knowledge
      ↓
Loader
      ↓
Validator
      ↓
Dependency Resolver
      ↓
Domain Objects
      ↓
Knowledge Registry
      ↓
Execution Engines
```

This architecture allows Beyond the Score to expand its analytical model while keeping the execution layer generic, the football knowledge explicit and every performance evaluation fully traceable.

# Knowledge Objects and Schemas

## Purpose

This section defines the canonical knowledge objects of the Football Knowledge Base and the minimum schema expected for each one.

The objective is to establish a consistent structure for:

* competencies;
* indicators;
* evidences;
* statistics;
* attributes;
* relationships;
* rules;
* model metadata.

These schemas act as contracts between declarative knowledge files, domain models, validation services and execution engines.

They define how football knowledge must be represented, but they do not prescribe a specific validation library or serialization implementation.

---

## Schema Design Principles

All FKB schemas must follow a common set of principles.

### Explicit Identity

Every primary knowledge object must have a stable canonical identifier.

### Human Readability

Definitions must remain understandable to football analysts and developers.

### Machine Readability

Fields must be structured and predictable enough for automated loading and validation.

### Referential Integrity

Objects must reference other knowledge objects through canonical identifiers.

### Minimal Duplication

Reusable definitions should exist in one canonical location and be referenced elsewhere.

### Extensibility

Schemas must support future fields without requiring architectural redesign.

### Traceability

Each analytical decision must be traceable to the definition that produced it.

### Separation of Definition and Evaluation

Knowledge objects define analytical concepts.

They must not store match-specific values or calculated scores.

---

## Common Metadata Schema

All primary knowledge objects should share a common metadata structure.

```yaml
id: chance_quality
name: Chance Quality
description: >
  Evaluates the accumulated danger of the scoring opportunities
  created by a team.

version: 1.0.0
status: experimental

tags:
  - attacking
  - creation
  - expected_goals

created_at: 2026-08-01
updated_at: 2026-08-01
```

### Required Common Fields

| Field         |   Type | Description                        |
| ------------- | -----: | ---------------------------------- |
| `id`          | string | Stable canonical identifier        |
| `name`        | string | Human-readable display name        |
| `description` | string | Definition of the knowledge object |
| `version`     | string | Semantic version of the definition |
| `status`      | string | Lifecycle status of the object     |

### Optional Common Fields

| Field        |         Type | Description                                     |
| ------------ | -----------: | ----------------------------------------------- |
| `tags`       | list[string] | Searchable classification labels                |
| `created_at` |         date | Initial creation date                           |
| `updated_at` |         date | Most recent definition update                   |
| `references` | list[object] | Supporting literature or internal documentation |
| `notes`      |       string | Additional implementation-independent notes     |

---

## Knowledge Status

The initial supported statuses are:

```text
draft
experimental
validated
deprecated
retired
```

### `draft`

The concept is still under construction and should not be used in official evaluations.

### `experimental`

The concept is structurally complete but still undergoing testing or validation.

### `validated`

The concept is approved for use in official model calculations.

### `deprecated`

The concept remains available for backward compatibility but should not be used in new model versions.

### `retired`

The concept is no longer supported by the active knowledge base.

Execution engines should normally process only objects with an allowed runtime status.

---

# Model Metadata Schema

The model metadata file describes the active Football Performance Model version represented by the FKB.

Suggested file:

```text
knowledge/model.yaml
```

Example:

```yaml
id: football_performance_model
name: Football Performance Model
version: 1.0.0
status: experimental

description: >
  Multidimensional and tactically neutral framework for evaluating
  team performance in football.

philosophy: >
  Playing well means fulfilling the fundamental competencies of the game
  with quality, precision, cohesion and consistency, without excessive
  performance oscillation throughout the match.

competencies:
  - build_up
  - progression
  - creation
  - finishing
  - defense
  - control

attributes:
  - precision
  - quality
  - organization
  - cohesion
  - consistency
  - efficiency
  - robustness
  - intensity
  - relation

default_output:
  minimum: 0
  maximum: 100

knowledge_version: 1.0.0
```

## Required Fields

| Field               |         Type | Description                             |
| ------------------- | -----------: | --------------------------------------- |
| `id`                |       string | Canonical model identifier              |
| `name`              |       string | Model display name                      |
| `version`           |       string | Football Performance Model version      |
| `status`            |       string | Current model lifecycle status          |
| `description`       |       string | Model overview                          |
| `philosophy`        |       string | Official definition of good performance |
| `competencies`      | list[string] | Competencies included in the model      |
| `attributes`        | list[string] | Attributes recognized by the model      |
| `knowledge_version` |       string | FKB content version                     |

## Optional Fields

| Field                   |         Type | Description                               |
| ----------------------- | -----------: | ----------------------------------------- |
| `default_output`        |       object | Default score range                       |
| `default_normalization` |       string | Default normalization rule                |
| `default_aggregation`   |       string | Default aggregation rule                  |
| `limitations`           | list[string] | General model limitations                 |
| `supported_levels`      | list[string] | Match, team, competition or season levels |

---

# Competency Schema

A Competency represents a fundamental football ability.

Suggested location:

```text
knowledge/competencies/
```

Example:

```yaml
id: creation
name: Chance Creation
description: >
  Represents the team's ability to transform possession and progression
  into dangerous attacking situations.

version: 1.0.0
status: experimental

question: >
  How effectively does the team create dangerous scoring opportunities?

indicators:
  - offensive_volume
  - chance_quality

attributes:
  - quality
  - organization
  - consistency
  - intensity

aggregation:
  rule: weighted_mean

output:
  minimum: 0
  maximum: 100

limitations:
  - Depends on the availability of attacking statistics.
  - Does not directly measure finishing execution.
```

## Required Fields

| Field         |         Type | Description                                    |
| ------------- | -----------: | ---------------------------------------------- |
| `id`          |       string | Canonical competency identifier                |
| `name`        |       string | Human-readable competency name                 |
| `description` |       string | Formal definition                              |
| `version`     |       string | Definition version                             |
| `status`      |       string | Lifecycle status                               |
| `question`    |       string | Analytical question answered by the competency |
| `indicators`  | list[string] | Indicators belonging to the competency         |
| `aggregation` |       object | Rule used to combine indicators                |
| `output`      |       object | Competency score range                         |

## Optional Fields

| Field                 |         Type | Description                                    |
| --------------------- | -----------: | ---------------------------------------------- |
| `attributes`          | list[string] | Main attributes associated with the competency |
| `weights`             |       object | Indicator-specific competency weights          |
| `limitations`         | list[string] | Known conceptual or data limitations           |
| `minimum_indicators`  |      integer | Minimum number of available indicators         |
| `missing_data_policy` |       string | Behavior when indicators are unavailable       |
| `interpretation`      |       object | Score-band interpretation                      |

## Validation Rules

A competency must:

* reference at least one indicator;
* reference only registered indicators;
* use a valid aggregation rule;
* define a coherent output range;
* avoid direct references to provider-specific fields;
* not contain match-specific values.

---

# Indicator Schema

An Indicator evaluates one observable dimension of a competency.

Suggested location:

```text
knowledge/indicators/
```

Example:

```yaml
id: chance_quality
name: Chance Quality
description: >
  Evaluates the accumulated danger of the scoring opportunities
  created by a team.

version: 1.0.0
status: experimental

competency: creation

question: >
  How much scoring danger did the team create?

evidences:
  - evidence: accumulated_goal_threat
    weight: 1.0
    required: true

attributes:
  - attribute: quality
    strength: primary

normalization:
  rule: competition_percentile
  scope: competition_season

aggregation:
  rule: weighted_mean

availability:
  rule: all_required_evidences

output:
  minimum: 0
  maximum: 100

interpretation:
  low: Limited accumulated scoring threat
  medium: Moderate accumulated scoring threat
  high: Strong accumulated scoring threat

limitations:
  - Depends on the reliability of expected goals data.
  - Does not evaluate shot selection independently.
```

## Required Fields

| Field           |         Type | Description                        |
| --------------- | -----------: | ---------------------------------- |
| `id`            |       string | Canonical indicator identifier     |
| `name`          |       string | Indicator display name             |
| `description`   |       string | Formal indicator definition        |
| `version`       |       string | Definition version                 |
| `status`        |       string | Lifecycle status                   |
| `competency`    |       string | Parent competency identifier       |
| `question`      |       string | Analytical question answered       |
| `evidences`     | list[object] | Evidence contributions             |
| `normalization` |       object | Normalization rule configuration   |
| `aggregation`   |       object | Evidence aggregation configuration |
| `availability`  |       object | Data availability policy           |
| `output`        |       object | Score range                        |

## Optional Fields

| Field                  |         Type | Description                                   |
| ---------------------- | -----------: | --------------------------------------------- |
| `attributes`           | list[object] | Attributes expressed by the indicator         |
| `interpretation`       |       object | Human-readable score meanings                 |
| `limitations`          | list[string] | Known weaknesses and boundaries               |
| `bias_controls`        | list[object] | Explicit bias mitigation rules                |
| `context_requirements` | list[string] | Required contextual information               |
| `fallback`             |       object | Alternative behavior for partial availability |
| `confidence`           |       object | Reliability or uncertainty configuration      |

## Evidence Contribution Fields

Each indicator evidence entry may contain:

```yaml
evidences:
  - evidence: accumulated_goal_threat
    weight: 1.0
    required: true
    contribution: positive
```

| Field          |    Type | Description                                   |
| -------------- | ------: | --------------------------------------------- |
| `evidence`     |  string | Referenced evidence identifier                |
| `weight`       |  number | Relative aggregation weight                   |
| `required`     | boolean | Whether the indicator depends on it           |
| `contribution` |  string | Positive, negative, neutral or contextual     |
| `role`         |  string | Primary, supporting, corrective or contextual |

## Validation Rules

An indicator must:

* belong to exactly one primary competency;
* reference at least one evidence;
* reference valid attributes and rules;
* have non-conflicting output boundaries;
* declare missing-data behavior;
* not duplicate evidence definitions;
* not embed provider-specific API mappings;
* not contain hardcoded match values.

---

# Evidence Schema

Evidence interprets one or more statistics as a football signal.

Suggested location:

```text
knowledge/evidences/
```

Example:

```yaml
id: accumulated_goal_threat
name: Accumulated Goal Threat
description: >
  Represents the total scoring danger generated by the team's
  attacking opportunities.

version: 1.0.0
status: experimental

phenomenon: >
  Accumulated danger created through scoring opportunities.

statistics:
  - statistic: expected_goals
    role: primary
    required: true

contribution:
  direction: positive

transformation:
  rule: identity

context:
  opponent_adjustment: false
  possession_adjustment: false

reliability:
  level: high
  rationale: >
    Expected goals directly estimates the probability value of
    scoring opportunities.

biases:
  - provider_model_dependency
  - competition_calibration_difference

limitations:
  - Quality depends on the external xG model.
  - Does not explain how chances were created.
```

## Required Fields

| Field            |         Type | Description                        |
| ---------------- | -----------: | ---------------------------------- |
| `id`             |       string | Canonical evidence identifier      |
| `name`           |       string | Evidence display name              |
| `description`    |       string | Formal evidence definition         |
| `version`        |       string | Definition version                 |
| `status`         |       string | Lifecycle status                   |
| `phenomenon`     |       string | Football phenomenon represented    |
| `statistics`     | list[object] | Statistics supporting the evidence |
| `contribution`   |       object | Default contribution behavior      |
| `transformation` |       object | Transformation applied before use  |

## Optional Fields

| Field           |         Type | Description                     |
| --------------- | -----------: | ------------------------------- |
| `context`       |       object | Contextual adjustments          |
| `reliability`   |       object | Evidence reliability assessment |
| `biases`        | list[string] | Known sources of bias           |
| `limitations`   | list[string] | Interpretation limits           |
| `prerequisites` | list[string] | Required contextual objects     |
| `units`         |       string | Resulting evidence unit         |
| `valid_range`   |       object | Acceptable transformed range    |

## Statistic Reference Fields

```yaml
statistics:
  - statistic: expected_goals
    role: primary
    required: true
    coefficient: 1.0
```

| Field         |    Type | Description                                 |
| ------------- | ------: | ------------------------------------------- |
| `statistic`   |  string | Canonical statistic identifier              |
| `role`        |  string | Primary, supporting, denominator or context |
| `required`    | boolean | Whether absence invalidates the evidence    |
| `coefficient` |  number | Optional transformation coefficient         |
| `direction`   |  string | Local contribution direction                |

## Validation Rules

An evidence must:

* represent a clearly defined football phenomenon;
* reference at least one statistic;
* identify required and optional statistics;
* declare a transformation;
* avoid indicator-specific weights;
* document relevant biases when known;
* not directly produce a final competency or BSI score.

---

# Statistic Schema

A Statistic represents a canonical measurable football variable.

Suggested location:

```text
knowledge/statistics/
```

Example:

```yaml
id: expected_goals
name: Expected Goals
description: >
  Sum of the estimated scoring probability of all shots taken
  by a team.

version: 1.0.0
status: validated

type: continuous
unit: goals
granularity: team_match

value:
  minimum: 0
  maximum: null

availability:
  level: conditional
  reason: >
    Available only in competitions supported by the provider's xG model.

quality:
  expected_reliability: high
  provider_dependency: high

aliases:
  api_football:
    - expected_goals
  provider_b:
    - xg

limitations:
  - Values may differ among providers.
  - Underlying shot models may not be publicly documented.
```

## Required Fields

| Field         |   Type | Description                      |
| ------------- | -----: | -------------------------------- |
| `id`          | string | Canonical statistic identifier   |
| `name`        | string | Human-readable statistic name    |
| `description` | string | Formal measurement definition    |
| `version`     | string | Definition version               |
| `status`      | string | Lifecycle status                 |
| `type`        | string | Numeric or categorical data type |
| `unit`        | string | Measurement unit                 |
| `granularity` | string | Observation level                |
| `value`       | object | Valid raw-value boundaries       |

## Optional Fields

| Field          |         Type | Description                                 |
| -------------- | -----------: | ------------------------------------------- |
| `availability` |       object | General availability profile                |
| `quality`      |       object | Expected reliability metadata               |
| `aliases`      |       object | Provider field mappings                     |
| `limitations`  | list[string] | Known measurement limitations               |
| `nullable`     |      boolean | Whether missing values are accepted         |
| `derived`      |      boolean | Whether the statistic is calculated         |
| `formula`      |       object | Derivation reference when applicable        |
| `category`     |       string | Attacking, passing, defending or contextual |

## Supported Statistic Types

Initial statistic types may include:

```text
integer
continuous
percentage
boolean
categorical
duration
rate
ratio
```

## Suggested Granularities

```text
event
player_match
team_match
match
team_competition
team_season
competition_season
```

## Validation Rules

A statistic must:

* have a canonical meaning independent of the provider;
* declare its type and unit;
* define its observation granularity;
* use valid value boundaries;
* keep provider aliases separate from football interpretation;
* document whether it is raw or derived.

---

# Attribute Schema

An Attribute describes how a competency or indicator is executed.

Suggested location:

```text
knowledge/attributes/
```

Example:

```yaml
id: quality
name: Quality
description: >
  Represents the value, danger or effectiveness of the actions
  performed by a team.

version: 1.0.0
status: experimental

question: >
  How valuable are the actions performed?

scope:
  - indicator
  - competency

applicable_competencies:
  - build_up
  - progression
  - creation
  - finishing
  - defense
  - control

interpretation:
  low: Actions produce limited value
  medium: Actions produce moderate value
  high: Actions consistently produce strong value

limitations:
  - Meaning depends on the indicator expressing the attribute.
```

## Required Fields

| Field         |         Type | Description                    |
| ------------- | -----------: | ------------------------------ |
| `id`          |       string | Canonical attribute identifier |
| `name`        |       string | Human-readable attribute name  |
| `description` |       string | Formal attribute definition    |
| `version`     |       string | Definition version             |
| `status`      |       string | Lifecycle status               |
| `question`    |       string | Analytical question answered   |
| `scope`       | list[string] | Applicable domain levels       |

## Optional Fields

| Field                     |         Type | Description                                 |
| ------------------------- | -----------: | ------------------------------------------- |
| `applicable_competencies` | list[string] | Competencies where the attribute may appear |
| `interpretation`          |       object | Human-readable meaning                      |
| `limitations`             | list[string] | Semantic boundaries                         |
| `related_attributes`      | list[string] | Conceptually related attributes             |
| `opposed_attributes`      | list[string] | Conceptually contrasting attributes         |

## Validation Rules

An attribute must:

* describe execution quality rather than a football action;
* remain transversal whenever possible;
* not duplicate a competency;
* not define direct calculations;
* be expressed through indicators or competency interpretations.

---

# Relationship Schema

A Relationship represents an explicit semantic connection between knowledge objects.

Suggested location:

```text
knowledge/relationships/
```

Example:

```yaml
id: chance_quality_expresses_quality
name: Chance Quality Expresses Quality
description: >
  Connects the Chance Quality indicator to the Quality attribute.

version: 1.0.0
status: validated

source:
  type: indicator
  id: chance_quality

relation: expresses

target:
  type: attribute
  id: quality

strength: primary

constraints:
  bidirectional: false
```

## Required Fields

| Field         |   Type | Description                       |
| ------------- | -----: | --------------------------------- |
| `id`          | string | Canonical relationship identifier |
| `name`        | string | Relationship display name         |
| `description` | string | Semantic meaning                  |
| `version`     | string | Definition version                |
| `status`      | string | Lifecycle status                  |
| `source`      | object | Origin knowledge object           |
| `relation`    | string | Relationship type                 |
| `target`      | object | Destination knowledge object      |

## Optional Fields

| Field         |   Type | Description                       |
| ------------- | -----: | --------------------------------- |
| `strength`    | string | Primary, secondary or contextual  |
| `constraints` | object | Relationship behavior             |
| `rationale`   | string | Analytical justification          |
| `valid_from`  | string | First model version supporting it |
| `valid_until` | string | Final model version supporting it |

## Initial Relationship Types

```text
belongs_to
contains
expresses
depends_on
supported_by
uses
requires
contextualizes
corrects
conflicts_with
derived_from
```

## Validation Rules

A relationship must:

* reference existing source and target objects;
* use a registered relationship type;
* respect allowed source-target combinations;
* avoid invalid circular dependencies;
* not duplicate relationships already represented canonically.

---

# Rule Schema

Rules define reusable evaluation behavior.

Suggested locations:

```text
knowledge/rules/normalization/
knowledge/rules/aggregation/
knowledge/rules/availability/
knowledge/rules/transformation/
```

A rule definition describes the contract and allowed parameters.

The executable implementation remains in Python.

Example normalization rule:

```yaml
id: competition_percentile
name: Competition Percentile
description: >
  Converts a raw value into its percentile position within a
  competition and season reference population.

version: 1.0.0
status: experimental

category: normalization

implementation: competition_percentile

inputs:
  - name: value
    type: number
    required: true
  - name: reference_population
    type: collection
    required: true

parameters:
  scope:
    type: string
    allowed:
      - competition_season
      - competition_round
    default: competition_season

output:
  type: continuous
  minimum: 0
  maximum: 100

constraints:
  minimum_population_size: 5
```

## Required Fields

| Field            |         Type | Description                    |
| ---------------- | -----------: | ------------------------------ |
| `id`             |       string | Canonical rule identifier      |
| `name`           |       string | Rule display name              |
| `description`    |       string | Rule behavior                  |
| `version`        |       string | Definition version             |
| `status`         |       string | Lifecycle status               |
| `category`       |       string | Rule category                  |
| `implementation` |       string | Registered executable strategy |
| `inputs`         | list[object] | Required inputs                |
| `output`         |       object | Expected output contract       |

## Optional Fields

| Field              |         Type | Description                                     |
| ------------------ | -----------: | ----------------------------------------------- |
| `parameters`       |       object | Configurable rule parameters                    |
| `constraints`      |       object | Operational restrictions                        |
| `fallback`         |       object | Behavior when conditions are not met            |
| `limitations`      | list[string] | Known rule limitations                          |
| `compatible_types` | list[string] | Supported statistic types                       |
| `deterministic`    |      boolean | Whether equal inputs always yield equal outputs |

## Initial Rule Categories

```text
normalization
aggregation
availability
transformation
weighting
bias_control
confidence
```

## Validation Rules

A rule must:

* reference a registered implementation;
* define compatible inputs and outputs;
* expose all configurable parameters;
* avoid football-specific indicator definitions;
* remain reusable across multiple knowledge objects whenever possible.

---

# Output Range Schema

Indicators, competencies and rules may define output ranges through a shared schema.

```yaml
output:
  minimum: 0
  maximum: 100
  type: continuous
  higher_is_better: true
```

## Fields

| Field              |    Type | Description                                  |
| ------------------ | ------: | -------------------------------------------- |
| `minimum`          |  number | Lowest valid output                          |
| `maximum`          |  number | Highest valid output                         |
| `type`             |  string | Continuous, integer, category or probability |
| `higher_is_better` | boolean | Default interpretation direction             |
| `unit`             |  string | Optional output unit                         |

The minimum value must be lower than the maximum value.

---

# Interpretation Schema

Knowledge objects may provide human-readable score interpretation.

```yaml
interpretation:
  bands:
    - minimum: 0
      maximum: 20
      label: very_low
      description: Very limited performance
    - minimum: 20
      maximum: 40
      label: low
      description: Below-average performance
    - minimum: 40
      maximum: 60
      label: medium
      description: Average performance
    - minimum: 60
      maximum: 80
      label: high
      description: Strong performance
    - minimum: 80
      maximum: 100
      label: very_high
      description: Exceptional performance
```

Interpretation bands must:

* cover the valid output range;
* not overlap;
* preserve deterministic boundaries;
* remain presentation-independent.

---

# Availability Schema

Availability rules describe whether a knowledge object can be evaluated with the available data.

```yaml
availability:
  rule: all_required_evidences
  minimum_coverage: 1.0
  on_missing:
    behavior: unavailable
```

## Fields

| Field              |         Type | Description                             |
| ------------------ | -----------: | --------------------------------------- |
| `rule`             |       string | Availability rule identifier            |
| `minimum_coverage` |       number | Required proportion of available inputs |
| `on_missing`       |       object | Missing-data behavior                   |
| `fallback`         |       string | Optional fallback definition            |
| `required_context` | list[string] | Additional contextual requirements      |

Supported missing-data behaviors may include:

```text
unavailable
partial_score
fallback
skip
error
```

Availability behavior must always be explicit for executable indicators.

---

# Normalization Configuration Schema

Indicators may reference normalization rules through local configuration.

```yaml
normalization:
  rule: competition_percentile
  scope: competition_season
  direction: positive
  clipping:
    minimum: 0
    maximum: 100
```

## Required Fields

| Field  |   Type | Description                   |
| ------ | -----: | ----------------------------- |
| `rule` | string | Normalization rule identifier |

## Optional Fields

| Field        |   Type | Description                 |
| ------------ | -----: | --------------------------- |
| `scope`      | string | Reference population scope  |
| `direction`  | string | Positive or inverse         |
| `parameters` | object | Rule-specific configuration |
| `clipping`   | object | Output clipping range       |
| `baseline`   | object | Comparative baseline        |

---

# Aggregation Configuration Schema

Indicators and competencies may combine inputs through aggregation rules.

```yaml
aggregation:
  rule: weighted_mean
  require_normalized_inputs: true
  minimum_inputs: 1
```

Weights may be declared in the local input references.

```yaml
evidences:
  - evidence: accumulated_goal_threat
    weight: 0.7
  - evidence: shots_on_target_pressure
    weight: 0.3
```

## Required Fields

| Field  |   Type | Description                 |
| ------ | -----: | --------------------------- |
| `rule` | string | Aggregation rule identifier |

## Optional Fields

| Field                       |    Type | Description                              |
| --------------------------- | ------: | ---------------------------------------- |
| `minimum_inputs`            | integer | Minimum usable inputs                    |
| `require_normalized_inputs` | boolean | Whether inputs must share a scale        |
| `parameters`                |  object | Rule-specific options                    |
| `weight_normalization`      | boolean | Whether weights should sum automatically |
| `missing_input_policy`      |  string | Behavior when inputs are absent          |

---

# Bias Control Schema

Indicators and evidences may declare explicit bias controls.

```yaml
bias_controls:
  - rule: opponent_strength_adjustment
    required: false
    rationale: >
      Reduces the effect of differences in opposition quality.
```

## Fields

| Field        |    Type | Description                      |
| ------------ | ------: | -------------------------------- |
| `rule`       |  string | Bias-control rule identifier     |
| `required`   | boolean | Whether the control is mandatory |
| `rationale`  |  string | Reason for applying the control  |
| `parameters` |  object | Local rule configuration         |

Bias controls must be visible and independently testable.

---

# Reference Schema

References to knowledge objects should use canonical identifiers.

Simple reference:

```yaml
competency: creation
```

Configured reference:

```yaml
attributes:
  - attribute: quality
    strength: primary
```

Qualified reference:

```yaml
target:
  type: statistic
  id: expected_goals
```

The validator must resolve every reference before registry initialization is completed.

---

# Complete Indicator Example

The following example demonstrates how the schemas interact in a complete indicator definition.

```yaml
id: chance_quality
name: Chance Quality
description: >
  Evaluates the accumulated scoring danger created by a team.

version: 1.0.0
status: experimental

competency: creation

question: >
  How much scoring danger did the team create?

evidences:
  - evidence: accumulated_goal_threat
    role: primary
    weight: 1.0
    required: true
    contribution: positive

attributes:
  - attribute: quality
    strength: primary

normalization:
  rule: competition_percentile
  scope: competition_season
  direction: positive

aggregation:
  rule: weighted_mean
  require_normalized_inputs: true
  minimum_inputs: 1

availability:
  rule: all_required_evidences
  minimum_coverage: 1.0
  on_missing:
    behavior: unavailable

output:
  minimum: 0
  maximum: 100
  type: continuous
  higher_is_better: true

interpretation:
  bands:
    - minimum: 0
      maximum: 20
      label: very_low
      description: Very limited accumulated scoring threat
    - minimum: 20
      maximum: 40
      label: low
      description: Limited accumulated scoring threat
    - minimum: 40
      maximum: 60
      label: medium
      description: Moderate accumulated scoring threat
    - minimum: 60
      maximum: 80
      label: high
      description: Strong accumulated scoring threat
    - minimum: 80
      maximum: 100
      label: very_high
      description: Exceptional accumulated scoring threat

bias_controls:
  - rule: competition_context
    required: true
    rationale: >
      Evaluates the result relative to the competition environment.

limitations:
  - Depends on the reliability of the expected goals model.
  - Does not measure shot selection independently.
  - Does not distinguish tactical methods of chance creation.

references:
  - type: internal_document
    target: football_performance_model.md
  - type: indicator_specification
    target: chance_quality
```

---

# Minimum Valid Definitions

The initial FKB implementation should support a reduced minimum schema before advanced metadata becomes mandatory.

## Minimum Competency

```yaml
id: creation
name: Chance Creation
description: >
  Represents the team's ability to create dangerous attacking situations.
version: 1.0.0
status: experimental
question: >
  How effectively does the team create scoring opportunities?
indicators:
  - chance_quality
aggregation:
  rule: weighted_mean
output:
  minimum: 0
  maximum: 100
```

## Minimum Indicator

```yaml
id: chance_quality
name: Chance Quality
description: >
  Evaluates the accumulated danger created by the team.
version: 1.0.0
status: experimental
competency: creation
question: >
  How much scoring danger did the team create?
evidences:
  - evidence: accumulated_goal_threat
    required: true
normalization:
  rule: competition_percentile
aggregation:
  rule: weighted_mean
availability:
  rule: all_required_evidences
output:
  minimum: 0
  maximum: 100
```

## Minimum Evidence

```yaml
id: accumulated_goal_threat
name: Accumulated Goal Threat
description: >
  Represents the total danger of the opportunities created.
version: 1.0.0
status: experimental
phenomenon: >
  Accumulated scoring danger.
statistics:
  - statistic: expected_goals
    required: true
contribution:
  direction: positive
transformation:
  rule: identity
```

## Minimum Statistic

```yaml
id: expected_goals
name: Expected Goals
description: >
  Sum of the scoring probability of all shots.
version: 1.0.0
status: validated
type: continuous
unit: goals
granularity: team_match
value:
  minimum: 0
  maximum: null
```

## Minimum Attribute

```yaml
id: quality
name: Quality
description: >
  Represents the value produced by the team's actions.
version: 1.0.0
status: experimental
question: >
  How valuable are the actions performed?
scope:
  - indicator
  - competency
```

## Minimum Rule

```yaml
id: weighted_mean
name: Weighted Mean
description: >
  Combines multiple numerical inputs according to declared weights.
version: 1.0.0
status: validated
category: aggregation
implementation: weighted_mean
inputs:
  - name: values
    type: collection
    required: true
  - name: weights
    type: collection
    required: true
output:
  type: continuous
```

---

# Schema Validation Levels

The FKB should apply validation in progressive levels.

## Level 1 — Syntax Validation

Verifies whether the file can be parsed.

Examples:

* valid YAML;
* valid indentation;
* valid scalar and collection syntax.

## Level 2 — Structural Validation

Verifies the schema contract.

Examples:

* required fields exist;
* field types are valid;
* enumerated values are supported.

## Level 3 — Reference Validation

Verifies whether referenced objects exist.

Examples:

* competency identifiers;
* evidence identifiers;
* statistic identifiers;
* rule identifiers.

## Level 4 — Semantic Validation

Verifies conceptual consistency.

Examples:

* output boundaries are coherent;
* evidence directions are valid;
* required inputs are declared;
* weights are compatible with the aggregation rule.

## Level 5 — Model Validation

Verifies whether the complete knowledge graph is valid.

Examples:

* all active indicators belong to active competencies;
* all model competencies are registered;
* circular dependencies are absent;
* deprecated objects are not used by validated definitions;
* the selected model version is internally consistent.

---

# Schema Evolution

Schemas are expected to evolve as the Football Performance Model matures.

Changes must distinguish between:

### Backward-Compatible Changes

Examples:

* adding optional fields;
* adding metadata;
* supporting new tags;
* adding new rule categories.

### Breaking Changes

Examples:

* renaming required fields;
* changing field meaning;
* changing reference formats;
* removing supported values;
* modifying required object relationships.

Breaking schema changes must increment the appropriate major version and include a migration strategy.

---

# Schema and Domain Model Alignment

Every primary schema must correspond to a domain representation.

```text
Competency YAML
        ↓
CompetencyDefinition

Indicator YAML
        ↓
IndicatorDefinition

Evidence YAML
        ↓
EvidenceDefinition

Statistic YAML
        ↓
StatisticDefinition

Attribute YAML
        ↓
AttributeDefinition

Relationship YAML
        ↓
RelationshipDefinition

Rule YAML
        ↓
RuleDefinition
```

The declarative schema and Python domain model must remain aligned.

A field should not exist in the schema without a defined domain meaning.

Likewise, football-specific fields should not exist only in Python without a corresponding declarative representation.

---

# Summary

The Knowledge Object schemas define the formal vocabulary of the Football Knowledge Base.

They ensure that football concepts are represented consistently, validated automatically and consumed generically by the execution layer.

The schemas establish clear boundaries between:

```text
Football concept
        ↓
Declarative definition
        ↓
Validated domain object
        ↓
Generic execution
        ↓
Traceable evaluation
```

By adopting explicit and versioned schemas, Beyond the Score can expand its analytical knowledge while preserving interpretability, consistency and architectural independence.

# Knowledge Loading and Validation Lifecycle

## Purpose

The Knowledge Loading and Validation Lifecycle defines how declarative football knowledge is discovered, parsed, validated, resolved and made available to the execution layer.

Its purpose is to guarantee that only structurally valid, semantically coherent and internally consistent knowledge enters the runtime registry.

The lifecycle protects the analytical system from:

* malformed knowledge files;
* incomplete definitions;
* unknown references;
* incompatible rules;
* duplicated identifiers;
* invalid dependency graphs;
* inconsistent model versions.

Knowledge files must be treated as untrusted input until the complete lifecycle has been successfully completed.

---

## Lifecycle Overview

The complete lifecycle is represented below.

```text
Knowledge Discovery
        │
        ▼
File Loading
        │
        ▼
Syntax Parsing
        │
        ▼
Structural Validation
        │
        ▼
Object Construction
        │
        ▼
Reference Resolution
        │
        ▼
Semantic Validation
        │
        ▼
Model-Level Validation
        │
        ▼
Registry Construction
        │
        ▼
Registry Freezing
        │
        ▼
Runtime Availability
```

Each stage has a specific responsibility and must produce explicit validation results.

A failure in any mandatory stage prevents the affected knowledge from entering the active registry.

---

# Knowledge Registry and Query Interface

## Purpose

The Knowledge Registry is the runtime access point to the Football Knowledge Base.

After declarative knowledge has been loaded, validated and resolved, the registry stores the resulting domain objects and exposes them through a stable, read-only query interface.

Its primary purpose is to isolate execution engines from:

* knowledge file locations;
* serialization formats;
* loading mechanisms;
* dependency resolution;
* validation procedures;
* internal storage structures.

Execution components should interact with football knowledge exclusively through the registry interface.

The registry therefore acts as the boundary between the Football Knowledge Base and the analytical execution layer.

---

## Core Principle

The registry follows a simple rule:

> Execution engines ask for knowledge. They do not search for knowledge.

An engine should never:

* open YAML files;
* know directory structures;
* parse definitions;
* resolve identifiers manually;
* reconstruct relationships;
* validate knowledge during evaluation.

Instead, it requests already validated domain objects from the registry.

Example:

```python
indicator = registry.get_indicator("chance_quality")
```

The engine can assume that the returned object:

* exists;
* passed structural validation;
* passed semantic validation;
* has valid dependencies;
* references registered rules;
* belongs to the active model version.

---

# Architectural Position

The registry exists at the end of the FKB initialization lifecycle and immediately before analytical execution.

```text
Declarative Knowledge
        │
        ▼
Loader
        │
        ▼
Validator
        │
        ▼
Reference Resolver
        │
        ▼
Domain Objects
        │
        ▼
Knowledge Registry
        │
        ├──────────────► Indicator Engine
        │
        ├──────────────► Competency Engine
        │
        ├──────────────► Explainability Services
        │
        └──────────────► Validation / Audit Tools
```

The registry does not calculate performance.

It provides trusted knowledge to components that do.

---

# Registry Responsibilities

The Knowledge Registry is responsible for:

* storing validated domain definitions;
* indexing objects by canonical identifier;
* exposing stable query operations;
* resolving knowledge relationships;
* exposing model metadata;
* exposing dependency information;
* supporting analytical traceability;
* preventing runtime mutation.

The registry is not responsible for:

* loading YAML files;
* parsing serialized content;
* validating raw definitions;
* retrieving match statistics;
* calculating evidence values;
* calculating indicators;
* calculating competency scores;
* calculating BSI or BSR.

These responsibilities belong to other architectural components.

---

# Registry Contents

The registry contains the active domain representation of the Football Knowledge Base.

Conceptually:

```text
KnowledgeRegistry
│
├── ModelDefinition
│
├── CompetencyDefinitions
│
├── IndicatorDefinitions
│
├── EvidenceDefinitions
│
├── StatisticDefinitions
│
├── AttributeDefinitions
│
├── RelationshipDefinitions
│
└── RuleDefinitions
```

Each collection is indexed by canonical identifier.

Conceptually:

```python
indicators = {
    "offensive_volume": ...,
    "chance_quality": ...,
    "shot_selection": ...,
}
```

The concrete internal data structure is an implementation detail.

Consumers depend only on the registry interface.

---

# Primary Query Interface

The initial registry should expose simple lookup operations.

```python
registry.get_model()

registry.get_competency("creation")

registry.get_indicator("chance_quality")

registry.get_evidence("accumulated_goal_threat")

registry.get_statistic("expected_goals")

registry.get_attribute("quality")

registry.get_rule("weighted_mean")
```

Each operation returns the corresponding validated domain definition.

Unknown identifiers should produce an explicit domain exception rather than returning ambiguous results.

Example:

```text
KnowledgeObjectNotFoundError

category: indicator
id: unknown_indicator
```

---

# Collection Queries

The registry should also support retrieving collections of knowledge objects.

Examples:

```python
registry.get_competencies()

registry.get_indicators()

registry.get_evidences()

registry.get_statistics()

registry.get_attributes()

registry.get_rules()
```

These operations expose the active objects for the selected model and runtime profile.

Returned collections should be read-only or immutable views.

---

# Relationship Queries

Execution and explainability services frequently need to navigate relationships between objects.

The registry should therefore expose relationship-oriented queries.

Examples:

```python
registry.get_indicators_by_competency("creation")

registry.get_evidences_by_indicator("chance_quality")

registry.get_statistics_by_evidence("accumulated_goal_threat")

registry.get_attributes_by_indicator("chance_quality")
```

Conceptually:

```text
creation
    │
    ▼
chance_quality
    │
    ▼
accumulated_goal_threat
    │
    ▼
expected_goals
```

The consumer should not need to manually traverse YAML references.

---

# Dependency Queries

The registry should support discovering the complete dependency chain of an executable concept.

Example:

```python
registry.get_indicator_dependencies("chance_quality")
```

Possible conceptual result:

```text
Indicator
└── chance_quality
    ├── Competency
    │   └── creation
    │
    ├── Evidence
    │   └── accumulated_goal_threat
    │       └── Statistic
    │           └── expected_goals
    │
    ├── Attribute
    │   └── quality
    │
    ├── Normalization Rule
    │   └── competition_percentile
    │
    ├── Aggregation Rule
    │   └── weighted_mean
    │
    └── Availability Rule
        └── all_required_evidences
```

Dependency queries are especially important for:

* execution planning;
* data requirement discovery;
* explainability;
* debugging;
* validation;
* auditing.

---

# Required Statistics Query

One of the most important registry operations is identifying which statistics are required to evaluate an analytical concept.

Example:

```python
registry.get_required_statistics("chance_quality")
```

Possible result:

```text
expected_goals
```

For a more complex indicator:

```text
Indicator
    ↓
Multiple Evidences
    ↓
Multiple Statistics
```

the registry should recursively resolve all required statistics.

This allows the execution layer to determine data requirements before attempting calculation.

---

# Competency Data Requirements

The same mechanism should operate at competency level.

Example:

```python
registry.get_required_statistics_for_competency("creation")
```

Conceptually:

```text
Creation
   │
   ├── Offensive Volume
   │      ├── total_shots
   │      └── shots_on_target
   │
   └── Chance Quality
          └── expected_goals
```

The registry may return the unique union:

```text
total_shots
shots_on_target
expected_goals
```

This enables efficient data-availability checks.

---

# Availability Queries

The registry should expose knowledge-level availability requirements without evaluating match data itself.

Example:

```python
registry.get_availability_requirements("chance_quality")
```

The result may describe:

* required evidences;
* required statistics;
* optional statistics;
* fallback definitions;
* minimum coverage;
* missing-data policy.

The registry describes the requirement.

Another component evaluates whether a specific match satisfies it.

---

# Attribute Queries

Attributes are transversal concepts and require dedicated navigation.

Examples:

```python
registry.get_indicators_by_attribute("quality")

registry.get_competencies_by_attribute("consistency")
```

This enables future analyses such as:

> Which parts of the model contribute to the Quality dimension?

or:

> Which indicators provide evidence about Consistency?

This capability may later support attribute-level analytical views without changing indicator definitions.

---

# Query Result Principles

Registry queries must follow several principles.

## Deterministic Results

The same registry state and query must always produce the same result.

## No Hidden Mutation

Queries must never modify knowledge objects.

## Explicit Failure

Unknown mandatory identifiers must produce explicit errors.

## Stable Ordering

Collection queries should use deterministic ordering.

Canonical identifier ordering is sufficient for the initial implementation.

## Domain Objects

Queries should return domain definitions rather than raw dictionaries whenever possible.

---

# Read-Only Interface

The registry is immutable after initialization.

Allowed:

```python
indicator = registry.get_indicator("chance_quality")
```

Not allowed:

```python
registry.add_indicator(...)
registry.remove_indicator(...)
registry.update_weight(...)
```

Knowledge changes occur through declarative definitions followed by a new initialization cycle.

This guarantees that all evaluations performed with one registry instance use the same knowledge state.

---

# Registry Metadata

The registry should expose metadata describing the knowledge state currently in use.

Example:

```python
registry.metadata
```

Conceptually:

```yaml
model_version: 1.0.0
knowledge_version: 1.0.0
schema_version: 1.0.0
runtime_profile: experimental
source_hash: abc123
```

This metadata should eventually accompany analytical results to support reproducibility.

---

# Query Interface Boundary

Execution services should depend on an interface rather than directly on the concrete registry implementation.

Conceptually:

```python
class KnowledgeQueryInterface:

    def get_indicator(self, indicator_id):
        ...

    def get_competency(self, competency_id):
        ...

    def get_evidence(self, evidence_id):
        ...

    def get_statistic(self, statistic_id):
        ...

    def get_rule(self, rule_id):
        ...
```

The concrete implementation may initially be:

```text
InMemoryKnowledgeRegistry
```

Future implementations could include:

```text
CachedKnowledgeRegistry
DatabaseKnowledgeRegistry
RemoteKnowledgeRegistry
```

without requiring changes to the Indicator Engine.

---

# Initial Implementation Scope

The first registry implementation should remain intentionally small.

The MVP requires:

```text
get_model()

get_competency(id)

get_indicator(id)

get_evidence(id)

get_statistic(id)

get_attribute(id)

get_rule(id)

get_indicators_by_competency(id)

get_required_statistics(id)
```

More advanced queries should only be implemented when an actual consumer requires them.

This avoids creating an unnecessarily complex query system before the analytical pipeline is operational.

---

# Example — Indicator Engine Interaction

The Indicator Engine receives an indicator identifier:

```text
chance_quality
```

It requests the definition:

```python
indicator = registry.get_indicator("chance_quality")
```

The definition references:

```text
Evidence:
accumulated_goal_threat

Normalization:
competition_percentile

Aggregation:
weighted_mean
```

The engine requests the required evidence definition:

```python
evidence = registry.get_evidence(
    "accumulated_goal_threat"
)
```

The evidence references:

```text
Statistic:
expected_goals
```

The required match statistic is then obtained from the data layer.

The complete interaction becomes:

```text
Indicator Engine
       │
       │ asks for
       ▼
Knowledge Registry
       │
       │ returns
       ▼
Indicator Definition
       │
       ▼
Evidence Definition
       │
       ▼
Statistic Requirement
       │
       ▼
Match Data Layer
```

The Indicator Engine never needs to know where the football definition originated.

---

# Example — Complete Query Flow

For:

```text
Chance Quality
```

the query flow may be represented as:

```text
registry.get_indicator("chance_quality")
                    │
                    ▼
            IndicatorDefinition
                    │
          ┌─────────┼─────────┐
          ▼         ▼         ▼
      Evidence   Attribute   Rules
          │
          ▼
      Statistic
```

The registry acts as the navigation layer over the validated football knowledge graph.

---

# Engine Dependency Rule

A fundamental dependency rule must be preserved:

```text
Engine → Registry → Knowledge
```

Never:

```text
Engine → YAML
```

Never:

```text
Engine → File System
```

Never:

```text
Engine → Provider-specific Knowledge
```

This rule protects the separation between football knowledge and execution.

---

# Testing Requirements

The initial registry should include tests for:

* successful lookup by canonical identifier;
* unknown identifier behavior;
* competency-to-indicator queries;
* indicator-to-evidence queries;
* evidence-to-statistic resolution;
* required-statistics resolution;
* deterministic collection ordering;
* registry immutability;
* metadata exposure.

Example:

```python
def test_chance_quality_requires_expected_goals():
    statistics = registry.get_required_statistics(
        "chance_quality"
    )

    assert "expected_goals" in statistics
```

These tests validate knowledge navigation rather than football calculations.

---

# Architectural Constraint

The registry must remain a knowledge-access component.

Business calculations must not gradually migrate into query methods.

Invalid:

```python
registry.calculate_chance_quality(...)
```

Valid:

```python
registry.get_indicator("chance_quality")
```

Calculation belongs to the Indicator Engine.

Knowledge retrieval belongs to the registry.

Maintaining this boundary is essential to prevent the FKB from becoming another execution layer.

---

# MVP Decision

For the first implementation, the Football Knowledge Base will use:

```text
Validated YAML Definitions
          ↓
Python Domain Objects
          ↓
In-Memory Knowledge Registry
          ↓
Read-Only Query Interface
          ↓
Indicator Engine
```

The registry will prioritize:

* simplicity;
* deterministic behavior;
* explicit errors;
* immutable knowledge;
* dependency resolution;
* testability.

Advanced search, databases, graph engines and remote knowledge services are intentionally outside the MVP scope.

---

# Summary

The Knowledge Registry provides the runtime boundary between football knowledge and analytical execution.

It transforms the validated Football Knowledge Base into a stable query interface that execution engines can consume without understanding storage, serialization or dependency-resolution details.

The core architectural relationship becomes:

```text
Football Knowledge
        ↓
Knowledge Registry
        ↓
Generic Engines
        ↓
Performance Evaluation
```

This preserves one of the fundamental principles of Beyond the Score:

> Football knowledge defines the model. Software executes it.


# Lifecycle Principles

The knowledge lifecycle follows several architectural principles.

## Fail Early

Invalid definitions should be rejected as close as possible to their source.

Syntax errors should not reach structural validation.

Unknown references should not reach execution.

Incompatible models should not enter the runtime registry.

---

## Fail Explicitly

Validation failures must produce structured and actionable error messages.

The system should identify:

* the affected file;
* the affected object;
* the invalid field;
* the validation stage;
* the expected condition;
* the observed value.

Generic errors such as `Invalid knowledge definition` are insufficient.

---

## Deterministic Initialization

Given the same knowledge version and the same loader configuration, initialization must always produce the same registry.

Loading order, validation results and resolved dependencies must be deterministic.

---

## No Partial Active State

The active registry must not expose a partially initialized knowledge graph.

The initialization process should either:

* produce a valid and complete registry; or
* fail before runtime access is enabled.

Experimental development tools may support partial validation, but production evaluation must use an internally consistent registry.

---

## Immutable Runtime Knowledge

After successful initialization, the active knowledge registry must become read-only.

Execution engines may query definitions, but they must not mutate them.

---

# Stage 1 — Knowledge Discovery

Knowledge Discovery identifies the declarative files that belong to the selected Football Knowledge Base version.

The discovery process searches configured knowledge directories such as:

```text
knowledge/
├── model.yaml
├── competencies/
├── indicators/
├── evidences/
├── statistics/
├── attributes/
├── relationships/
└── rules/
```

Its responsibilities include:

* locating supported files;
* classifying files by knowledge category;
* ignoring unsupported files;
* applying deterministic ordering;
* recording source paths;
* detecting unexpected directory structures.

The discovery stage does not parse file contents.

It produces a catalog of candidate knowledge sources.

Conceptual result:

```python
KnowledgeSource(
    category="indicator",
    path="knowledge/indicators/chance_quality.yaml",
    format="yaml",
)
```

---

## Supported File Discovery

The initial implementation should recognize:

```text
.yaml
.yml
```

JSON support may be added later, but the active knowledge version should avoid mixing formats unnecessarily.

Generated files, temporary files and editor artifacts must be ignored.

Examples include:

```text
.tmp
.bak
.swp
__pycache__
.DS_Store
```

---

## Deterministic Discovery Order

Files must be ordered consistently before loading.

A recommended order is:

```text
1. Model metadata
2. Statistics
3. Attributes
4. Competencies
5. Rules
6. Evidences
7. Indicators
8. Relationships
```

Within each category, files should be ordered lexicographically by canonical path.

This makes initialization reproducible and simplifies debugging.

---

# Stage 2 — File Loading

The File Loading stage reads the discovered knowledge sources.

Its responsibilities include:

* opening the source file;
* decoding its contents;
* preserving path information;
* detecting empty files;
* reporting access failures;
* forwarding raw content to the parser.

The loader must not silently skip unreadable files.

Example conceptual interface:

```python
content = file_loader.read(source)
```

Possible failures include:

* file not found;
* permission denied;
* unsupported encoding;
* empty required file;
* unexpected binary content.

---

# Stage 3 — Syntax Parsing

Syntax Parsing converts serialized file content into an intermediate data structure.

For YAML, the result will typically be dictionaries, collections and scalar values.

Conceptually:

```python
raw_definition = yaml_parser.parse(content)
```

At this stage, the parser verifies only serialization syntax.

It does not verify football meaning or domain rules.

---

## Syntax Validation Examples

The parser should detect:

* invalid indentation;
* malformed collections;
* duplicated YAML keys;
* invalid scalar syntax;
* unsupported YAML constructs;
* multiple root objects where one is expected;
* empty root definitions.

Example invalid definition:

```yaml
id: chance_quality
name: Chance Quality
  competency: creation
```

This should fail during parsing rather than during domain validation.

---

## Safe Parsing

The FKB must use safe serialization parsers.

Declarative files must never be allowed to execute arbitrary Python objects or application code.

The knowledge layer is data, not executable source code.

---

# Stage 4 — Structural Validation

Structural Validation verifies whether the parsed definition conforms to the schema expected for its knowledge category.

This stage evaluates:

* required fields;
* field types;
* enumerated values;
* nested object structure;
* local numeric constraints;
* supported metadata fields.

Example:

```yaml
id: chance_quality
evidences: accumulated_goal_threat
```

This definition is structurally invalid because `evidences` must be a collection.

---

## Structural Validation Responsibilities

For an indicator, structural validation may verify that:

* `id` is a non-empty string;
* `name` is present;
* `version` follows the expected format;
* `status` is supported;
* `competency` is a string;
* `evidences` is a non-empty collection;
* `normalization` is an object;
* `aggregation` is an object;
* `availability` is an object;
* `output.minimum` and `output.maximum` are numeric.

Structural validation does not yet verify whether referenced objects exist.

---

## Unknown Fields

Unknown fields should normally produce validation warnings or errors, depending on configuration.

Strict mode should reject unknown fields.

Development mode may report them as warnings to assist schema evolution.

A misspelled field must not be silently ignored.

Example:

```yaml
competecy: creation
```

Without strict validation, this mistake could remain unnoticed.

---

# Stage 5 — Object Construction

After structural validation, the parsed definition is converted into a typed domain object.

Examples include:

```text
CompetencyDefinition
IndicatorDefinition
EvidenceDefinition
StatisticDefinition
AttributeDefinition
RelationshipDefinition
RuleDefinition
```

Conceptually:

```python
indicator = IndicatorDefinition.from_mapping(raw_definition)
```

Object construction provides:

* typed fields;
* normalized metadata;
* controlled enumerations;
* immutable value objects where appropriate;
* consistent internal representation.

At this stage, references may still be represented as unresolved canonical identifiers.

Example:

```python
indicator.competency_id == "creation"
```

The referenced `CompetencyDefinition` is resolved later.

---

## Construction Invariants

Some invariants may be enforced directly by domain constructors.

Examples:

* identifiers cannot be empty;
* output minimum must be lower than maximum;
* weights cannot be non-numeric;
* version values cannot be malformed;
* required collections cannot be empty.

Construction failures must include the originating source path.

---

# Stage 6 — Canonical Identifier Registration

Before resolving relationships, all valid domain objects must be provisionally indexed by category and canonical identifier.

Example:

```text
statistic:expected_goals
attribute:quality
competency:creation
evidence:accumulated_goal_threat
indicator:chance_quality
```

This provisional index supports dependency lookup.

It is not yet the active runtime registry.

---

## Duplicate Identifier Detection

Duplicate canonical identifiers within the same category must be rejected.

Example:

```text
knowledge/indicators/chance_quality.yaml
knowledge/indicators/chance_quality_v2.yaml
```

If both declare:

```yaml
id: chance_quality
```

initialization must fail unless the knowledge-versioning architecture explicitly supports multiple versions simultaneously.

The initial implementation should allow only one active definition per category and identifier.

---

## Cross-Category Identifiers

The same identifier may exist in different categories.

Example:

```text
competency:control
attribute:control
```

The provisional index must therefore use qualified identifiers internally.

---

# Stage 7 — Reference Resolution

Reference Resolution connects domain objects through canonical identifiers.

Examples include:

```text
Indicator → Competency
Indicator → Evidence
Indicator → Attribute
Indicator → Rule
Evidence → Statistic
Competency → Indicator
Relationship → Source and Target
```

The resolver transforms unresolved references into validated associations or registry lookups.

---

## Resolution Example

Given:

```yaml
id: chance_quality
competency: creation

evidences:
  - evidence: accumulated_goal_threat

attributes:
  - attribute: quality
```

The resolver must confirm the existence of:

```text
competency:creation
evidence:accumulated_goal_threat
attribute:quality
```

If any dependency is missing, the indicator cannot become active.

---

## Unresolved References

An unresolved reference must produce an error containing:

* source object;
* source file;
* referenced category;
* referenced identifier;
* field containing the reference.

Example:

```text
ReferenceResolutionError

Source:
  indicator:chance_quality

File:
  knowledge/indicators/chance_quality.yaml

Field:
  evidences[0].evidence

Unknown reference:
  evidence:accumulated_goal_threat
```

---

## Circular Dependencies

The resolver must detect prohibited circular dependencies.

Example:

```text
Indicator A depends on Indicator B
Indicator B depends on Indicator A
```

Not every bidirectional relationship is invalid.

For example, a competency listing its indicators while each indicator references its competency represents mirrored membership, not necessarily an execution dependency.

The validator must distinguish:

* semantic bidirectionality;
* duplicated relationships;
* actual computational dependency cycles.

---

# Stage 8 — Semantic Validation

Semantic Validation verifies whether structurally valid and resolved objects make sense according to domain rules.

It evaluates the meaning and compatibility of definitions.

Examples include:

* an indicator belongs to one valid primary competency;
* evidence roles are compatible with the aggregation rule;
* required statistics exist at the expected granularity;
* output ranges are coherent;
* interpretation bands cover the output;
* availability policies match required inputs;
* rule parameters are supported;
* attribute associations are valid.

---

## Semantic Validation Examples

### Output Range Consistency

Invalid:

```yaml
output:
  minimum: 100
  maximum: 0
```

### Interpretation Band Overlap

Invalid:

```yaml
bands:
  - minimum: 0
    maximum: 60
  - minimum: 50
    maximum: 100
```

### Invalid Weight

Invalid:

```yaml
weight: -0.5
```

when the selected aggregation rule does not support negative weights.

### Missing Required Availability Behavior

Invalid:

```yaml
evidences:
  - evidence: accumulated_goal_threat
    required: true
```

without a valid policy for missing required evidence.

### Incompatible Granularity

Potentially invalid:

```text
Indicator level:
team_match

Required statistic:
player_season
```

unless an explicit transformation or aggregation path is declared.

---

# Stage 9 — Model-Level Validation

Model-Level Validation verifies the Football Knowledge Base as a complete knowledge graph.

Unlike object-level validation, this stage evaluates global consistency.

It ensures that individual valid objects form a valid analytical model together.

---

## Model-Level Validation Responsibilities

The validator should verify that:

* all competencies declared in `model.yaml` exist;
* all attributes declared in the model exist;
* all active indicators belong to active competencies;
* competency indicator lists and indicator competency references agree;
* validated objects do not depend on draft or retired objects;
* all required rules have registered implementations;
* the model contains no prohibited dependency cycles;
* the selected model version is internally consistent;
* every executable indicator has complete data requirements;
* no orphaned validated objects exist unintentionally.

---

## Mirrored Relationship Consistency

Some relationships may appear on both sides.

Example:

```yaml
# creation.yaml
indicators:
  - chance_quality
```

```yaml
# chance_quality.yaml
competency: creation
```

The validator must confirm that both declarations agree.

If they disagree, initialization should fail or identify one source as canonical.

Example conflict:

```text
Competency creation contains chance_quality.

Indicator chance_quality declares competency finishing.
```

This conflict must never reach runtime.

A future simplification may choose one canonical direction and derive the reverse relationship automatically.

---

# Stage 10 — Rule Implementation Validation

Declarative rules reference executable strategies registered in Python.

Example:

```yaml
implementation: weighted_mean
```

The lifecycle must verify that the corresponding implementation exists.

Conceptually:

```python
rule_implementations.get("weighted_mean")
```

A rule definition without a registered implementation cannot be executed.

---

## Implementation Contract Validation

The validator should also verify compatibility between the declarative rule contract and the executable strategy.

It may check:

* supported input types;
* required parameters;
* output type;
* deterministic behavior;
* compatible knowledge categories;
* declared constraints.

This prevents semantic divergence between YAML definitions and Python implementations.

---

# Stage 11 — Registry Construction

After all mandatory validation stages succeed, the system constructs the Knowledge Registry.

The registry stores validated domain objects indexed by category and canonical identifier.

Conceptually:

```python
registry = KnowledgeRegistry(
    model=model_definition,
    competencies=competencies,
    indicators=indicators,
    evidences=evidences,
    statistics=statistics,
    attributes=attributes,
    relationships=relationships,
    rules=rules,
)
```

The registry becomes the official runtime representation of the FKB.

---

## Registry Initialization Requirements

The registry must not be created from:

* raw mappings;
* unvalidated objects;
* unresolved references;
* mixed knowledge versions;
* partially loaded categories.

Registry construction represents successful knowledge-base initialization.

---

# Stage 12 — Registry Freezing

After construction, the registry must become immutable for normal runtime use.

Freezing prevents:

* accidental definition changes;
* inconsistent evaluations within the same run;
* mutation by execution engines;
* hidden changes to weights or rules;
* corruption caused by shared references.

Conceptually:

```python
registry.freeze()
```

After freezing, mutation attempts should raise an explicit exception.

---

## Runtime Immutability Scope

The following should remain immutable:

* canonical identifiers;
* definitions;
* associations;
* weights;
* rules;
* status;
* model metadata;
* version information.

Calculated outputs are not stored in the registry.

They belong to separate evaluation objects.

---

# Stage 13 — Runtime Availability

Once frozen, the registry may be exposed to execution services.

Examples:

```python
indicator = registry.get_indicator("chance_quality")
competency = registry.get_competency("creation")
statistics = registry.get_required_statistics("chance_quality")
```

The engines can now safely assume that:

* the returned definition is valid;
* references are resolvable;
* required rules exist;
* the active knowledge graph is internally consistent.

Execution services should not repeat full FKB validation during every evaluation.

---

# Validation Modes

The Football Knowledge Base may support multiple validation modes.

## Strict Mode

Strict mode is intended for:

* automated tests;
* official model releases;
* production evaluation;
* continuous integration.

It should treat all integrity violations as errors.

Unknown fields and deprecated dependencies should normally fail validation.

---

## Development Mode

Development mode assists knowledge authoring.

It may:

* collect multiple errors before failing;
* expose detailed diagnostics;
* allow draft definitions;
* report some non-critical issues as warnings;
* validate individual files without activating the registry.

Development mode must not silently convert invalid knowledge into active runtime definitions.

---

## Audit Mode

Audit mode analyzes the knowledge base without constructing an execution-ready registry.

It may report:

* unused objects;
* deprecated references;
* missing documentation;
* low-confidence evidences;
* unavailable statistics;
* inconsistent metadata;
* incomplete indicator coverage;
* version drift.

Audit mode supports model governance and long-term maintenance.

---

# Validation Severity Levels

Validation findings should have explicit severity.

```text
error
warning
info
```

## Error

An error prevents the knowledge object or complete registry from becoming active.

Examples:

* invalid YAML;
* missing required field;
* unknown mandatory reference;
* duplicate identifier;
* invalid output range;
* missing rule implementation.

## Warning

A warning identifies a non-blocking issue that may reduce quality or maintainability.

Examples:

* missing optional description;
* deprecated dependency;
* low-confidence evidence;
* missing supporting reference;
* unusual but valid configuration.

## Information

An informational finding provides contextual diagnostics.

Examples:

* draft object ignored by the runtime profile;
* optional statistic unavailable;
* fallback policy selected;
* default configuration applied.

Official model releases should define which warning categories are permitted.

---

# Error Taxonomy

The initial FKB implementation should use a structured error hierarchy.

```text
KnowledgeBaseError
├── KnowledgeDiscoveryError
├── KnowledgeFileError
│   ├── FileReadError
│   └── UnsupportedFormatError
├── KnowledgeParseError
├── KnowledgeSchemaError
├── KnowledgeConstructionError
├── DuplicateIdentifierError
├── ReferenceResolutionError
├── KnowledgeSemanticError
├── KnowledgeCompatibilityError
├── KnowledgeVersionError
├── RuleImplementationError
├── KnowledgeModelError
└── RegistryInitializationError
```

This hierarchy allows applications and tests to distinguish different failure causes.

---

# Validation Finding Structure

Every validation finding should contain structured context.

Conceptual model:

```python
ValidationFinding(
    severity="error",
    code="FKB_UNKNOWN_REFERENCE",
    message="Unknown evidence reference.",
    category="indicator",
    object_id="chance_quality",
    file_path="knowledge/indicators/chance_quality.yaml",
    field_path="evidences[0].evidence",
    observed_value="accumulated_goal_threat",
    expected="Registered evidence identifier",
)
```

Recommended fields include:

| Field            | Description                        |
| ---------------- | ---------------------------------- |
| `severity`       | Error, warning or information      |
| `code`           | Stable machine-readable error code |
| `message`        | Human-readable explanation         |
| `category`       | Knowledge-object category          |
| `object_id`      | Affected canonical identifier      |
| `file_path`      | Source file                        |
| `field_path`     | Exact affected field               |
| `observed_value` | Invalid or unexpected value        |
| `expected`       | Expected condition                 |
| `suggestion`     | Optional corrective guidance       |

Stable error codes make tests and automated tooling more reliable.

---

# Error Collection Strategy

Validation should collect multiple independent findings where possible.

For example, a development validation command should not stop after discovering the first missing reference if it can safely identify five additional issues.

However, some failures prevent subsequent analysis.

Examples include:

* unreadable file;
* invalid YAML root;
* unknown knowledge category;
* failed domain-object construction.

The validator must distinguish recoverable validation failures from blocking parser failures.

---

# Invalid Knowledge Behavior

The behavior for invalid definitions depends on the initialization context.

## Complete Runtime Initialization

If any required active object is invalid, registry initialization must fail.

No partial active registry should be exposed.

## Individual Development Validation

A single object may be validated independently and return findings without building the registry.

## Optional or Draft Knowledge

Draft definitions may be excluded from the active model when explicitly allowed by the runtime profile.

They must still pass minimum syntax and structural validation.

## Deprecated Knowledge

Deprecated objects may remain loadable for compatibility but should generate warnings when referenced by new validated definitions.

## Retired Knowledge

Retired objects should not enter the active registry.

---

# Runtime Profiles

The knowledge loader may support profiles defining which objects are active.

Example:

```yaml
runtime_profile:
  allowed_statuses:
    - experimental
    - validated

  fail_on_warnings: false

  include_deprecated: false
  include_draft: false
```

Profiles allow the same knowledge repository to support development and official model execution without changing object definitions.

The selected profile must be recorded in the registry metadata.

---

# Model Version Selection

The loader must initialize one explicit model version.

The version may be selected through:

* application configuration;
* command-line argument;
* environment variable;
* model manifest.

Example:

```text
FPM version: 1.0.0
FKB version: 1.2.0
Schema version: 1.0.0
```

These versions represent different concerns and must not be treated as interchangeable.

---

## Version Compatibility

The lifecycle must verify compatibility among:

* Football Performance Model version;
* Knowledge Base content version;
* schema version;
* rule implementation version;
* application version where required.

An incompatible combination must fail before registry construction.

---

# Validation Command

The project should eventually expose a dedicated validation command.

Conceptually:

```bash
python -m src.knowledge_base validate
```

Possible options:

```bash
python -m src.knowledge_base validate --strict
python -m src.knowledge_base validate --audit
python -m src.knowledge_base validate --category indicators
python -m src.knowledge_base validate --object chance_quality
```

Expected output:

```text
Football Knowledge Base Validation

Files discovered: 48
Objects constructed: 48
References resolved: 112
Errors: 0
Warnings: 3
Status: VALID
```

A non-zero process exit code should be returned when blocking errors exist.

---

# Continuous Integration

FKB validation must become part of the automated test pipeline.

Recommended CI checks include:

```text
YAML syntax validation
        ↓
Schema validation
        ↓
Reference validation
        ↓
Semantic validation
        ↓
Model integrity validation
        ↓
Rule implementation validation
        ↓
Knowledge audit
```

A pull request that introduces invalid active knowledge should not be merged.

---

# Validation Testing Strategy

The lifecycle should be covered by multiple test levels.

## Unit Tests

Test individual validators and parsers.

Examples:

* duplicate identifier detection;
* output-range validation;
* unknown field detection;
* version parsing;
* weight validation.

## Integration Tests

Test multiple knowledge files together.

Examples:

* evidence resolving a statistic;
* indicator resolving evidence and competency;
* complete model initialization;
* rule implementation registration.

## Invalid Fixture Tests

Store intentionally invalid knowledge fixtures.

Examples:

```text
tests/fixtures/knowledge/invalid/
├── duplicate_indicator/
├── unknown_evidence/
├── invalid_output_range/
├── circular_dependency/
└── missing_rule_implementation/
```

Each fixture should verify the expected structured failure.

## Snapshot or Contract Tests

Validate that stable definitions produce expected domain-object representations and dependency graphs.

---

# Initialization Performance

Correctness and interpretability are more important than initialization speed in the first FKB version.

The knowledge base is expected to contain a manageable number of definitions and can be fully validated during application startup.

Potential future optimizations include:

* parsed-definition caching;
* validated registry snapshots;
* incremental validation;
* dependency-based invalidation;
* parallel file parsing.

Optimizations must not weaken validation guarantees.

---

# Lifecycle Traceability

The registry should retain initialization metadata.

Example:

```yaml
initialization:
  model_version: 1.0.0
  knowledge_version: 1.0.0
  schema_version: 1.0.0
  runtime_profile: experimental
  loaded_objects: 48
  warnings: 2
  source_hash: abc123
```

This metadata allows an evaluation result to be traced back to the exact knowledge state used during execution.

---

# Evaluation Reproducibility

Every analytical output should eventually record:

* model version;
* FKB version;
* registry source hash;
* indicator definition versions;
* rule implementation versions;
* relevant data-provider metadata.

This ensures that historical scores can be reproduced or explained after the knowledge base evolves.

---

# Complete Initialization Sequence

The complete initialization sequence can be summarized as follows:

```text
1. Select model and runtime profile
2. Discover knowledge files
3. Read source content
4. Parse YAML safely
5. Validate object schemas
6. Construct typed domain objects
7. Register provisional identifiers
8. Detect duplicate definitions
9. Resolve object references
10. Validate object semantics
11. Validate rule implementations
12. Validate complete model integrity
13. Construct the Knowledge Registry
14. Attach initialization metadata
15. Freeze the registry
16. Expose read-only runtime access
```

Any blocking failure before step fifteen prevents the registry from becoming active.

---

# Separation of Lifecycle Responsibilities

The lifecycle should be divided among specialized components.

```text
KnowledgeDiscoverer
    Locates and classifies source files.

KnowledgeFileLoader
    Reads serialized content.

KnowledgeParser
    Converts YAML into raw mappings.

SchemaValidator
    Validates fields and local structure.

DomainObjectFactory
    Constructs typed definitions.

KnowledgeIndexer
    Registers provisional identifiers.

ReferenceResolver
    Resolves dependencies.

SemanticValidator
    Applies domain rules.

ModelValidator
    Validates the complete knowledge graph.

RuleImplementationRegistry
    Connects declarative rules to executable strategies.

KnowledgeRegistryBuilder
    Creates the final registry.

KnowledgeRegistry
    Exposes immutable runtime knowledge.
```

These responsibilities may initially be combined into fewer Python modules, but their conceptual boundaries should remain explicit.

---

# Summary

The Knowledge Loading and Validation Lifecycle ensures that declarative football knowledge becomes trusted runtime knowledge through a deterministic and fully validated process.

```text
Files
  ↓
Parsed Definitions
  ↓
Structurally Valid Objects
  ↓
Resolved Knowledge Graph
  ↓
Semantically Valid Model
  ↓
Immutable Registry
  ↓
Execution Engines
```

This lifecycle prevents invalid assumptions, broken references and inconsistent definitions from silently affecting analytical results.

By treating knowledge initialization as a strict architectural process, Beyond the Score preserves the reliability, interpretability and reproducibility of the Football Performance Model.

1. Purpose
2. Core Principle
3. Architectural Role
4. Problem Statement
5. Scope and Responsibilities
   5.1 Knowledge Base Responsibilities
   5.2 Outside the FKB Scope
   5.3 Initial Scope
6. Knowledge Model
   6.1 Knowledge Categories
   6.2 Source of Truth
   6.3 Declarative Knowledge
   6.4 Knowledge and Evaluation Separation
7. Design Principles
8. Knowledge Architecture
   8.1 Architectural Approach
   8.2 Architecture Overview
   8.3 Architectural Layers
   8.4 Proposed Directory Structure
   8.5 Serialization Format
   8.6 Python Responsibilities
   8.7 Architectural Boundaries
9. Identity and References
   9.1 Canonical Identifiers
   9.2 Namespaces
   9.3 References Between Knowledge Objects
   9.4 Embedded Definitions vs References
   9.5 Dependency Resolution
   9.6 Provider Independence
10. Runtime Architecture
   10.1 Loading Layer
   10.2 Validation Layer
   10.3 Domain Representation Layer
   10.4 Registry and Query Layer
   10.5 Read-Only Runtime Model
11. Knowledge Objects and Schemas
   11.1 Schema Design Principles
   11.2 Common Metadata
   11.3 Knowledge Status
   11.4 Model Metadata
   11.5 Competency Schema
   11.6 Indicator Schema
   11.7 Evidence Schema
   11.8 Statistic Schema
   11.9 Attribute Schema
   11.10 Relationship Schema
   11.11 Rule Schema
12. Shared Schema Components
   12.1 Output Range
   12.2 Interpretation
   12.3 Availability
   12.4 Normalization
   12.5 Aggregation
   12.6 Bias Control
   12.7 References
13. Complete Definition Examples
   13.1 Complete Indicator Example
   13.2 Minimum Valid Definitions
14. Knowledge Loading and Validation Lifecycle
   14.1 Lifecycle Overview
   14.2 Lifecycle Principles
   14.3 Discovery
   14.4 Loading and Parsing
   14.5 Structural Validation
   14.6 Object Construction
   14.7 Identifier Registration
   14.8 Reference Resolution
   14.9 Semantic Validation
   14.10 Model-Level Validation
   14.11 Rule Implementation Validation
   14.12 Registry Construction and Freezing
   14.13 Runtime Availability
15. Validation Operations
   15.1 Validation Modes
   15.2 Severity Levels
   15.3 Error Taxonomy
   15.4 Validation Finding Structure
   15.5 Invalid Knowledge Behavior
   15.6 Runtime Profiles
16. Versioning and Compatibility
   16.1 Model Version Selection
   16.2 Version Compatibility
   16.3 Schema Evolution
17. Testing and Continuous Integration
   17.1 Validation Command
   17.2 Continuous Integration
   17.3 Testing Strategy
18. Traceability and Reproducibility
19. Initial Architectural Decisions
20. Summary
