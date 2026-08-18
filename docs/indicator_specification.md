# Indicator Specification

## 1. Purpose

This document defines the conceptual and technical specification of the performance indicators used by the Football Performance Model.

Each indicator must describe:

* what it measures;
* why it exists;
* which statistics it uses;
* how those statistics contribute;
* which competency it supports;
* its expected output;
* its limitations;
* its availability rules;
* its confidence level;
* the decisions that still require empirical validation.

The purpose of this document is to ensure that every indicator implemented by the Beyond the Score project has a clear football meaning and does not exist merely because a statistic is available.

---

# 2. Indicator Template

Each indicator must include the following sections:

```text
Name
Identifier
Version
Status
Related Competency
Related Attributes
Purpose
Conceptual Definition
Interpretation
Inputs
Input Roles
Calculation Strategy
Normalization Strategy
Output Range
Availability Rules
Confidence Rules
Interaction With Other Indicators
Limitations
Validation Requirements
Open Decisions
```

---

# 3. Offensive Volume

## 3.1 General Information

**Name:** Offensive Volume
**Identifier:** `offensive_volume`
**Version:** `0.1`
**Status:** Conceptually defined; calculation pending validation
**Related Competency:** Creation
**Related Attributes:** Volume, offensive presence, repetition
**Output Range:** `0–100`

---

## 3.2 Purpose

The Offensive Volume indicator estimates how frequently a team sustains attacking activity and converts its offensive actions into observable threats against the opponent’s goal.

It is designed to measure offensive frequency and presence.

It does not measure the quality of the opportunities created, the accuracy of finishing or the efficiency of converting chances into goals.

---

## 3.3 Conceptual Definition

> **Offensive Volume measures how frequently a team maintains attacking activity and transforms its actions into recurring threats against the opponent’s goal.**

The indicator focuses on repetition.

A team with high Offensive Volume should be capable of reaching the final stage of offensive actions multiple times during the match.

The indicator answers:

> **How frequently did the team manage to turn its attacking activity into finishing situations or sustained pressure near the opponent’s goal?**

---

## 3.4 Interpretation

A high Offensive Volume score indicates that the team:

* frequently reached finishing situations;
* sustained offensive presence;
* repeatedly applied pressure near the opponent’s goal;
* managed to transform possession or transition into attacking actions.

A low score indicates that the team:

* rarely reached finishing situations;
* showed limited offensive presence;
* struggled to convert possession into threats;
* produced few observable attacking actions.

A high score does not necessarily indicate that the team created good chances or attacked efficiently.

---

## 3.5 Inputs

The initial version may use the following statistics:

| Statistic         | Role                                                   |
| ----------------- | ------------------------------------------------------ |
| `shots`           | Primary evidence of completed offensive actions        |
| `shots_on_target` | Evidence of actions that generated direct threat       |
| `blocked_shots`   | Evidence of attacks reaching the finishing stage       |
| `corners`         | Complementary evidence of sustained offensive pressure |

---

## 3.6 Input Roles

### Shots

Represents the number of offensive actions that reached a finishing attempt.

It should serve as the primary volume input.

**Conceptual contribution:** High

---

### Shots on Target

Represents the number of finishing actions directed toward the goal.

It contributes to volume because it confirms that the attack generated an observable threat.

It must not dominate the indicator because finishing precision is evaluated separately.

**Conceptual contribution:** Medium to high

---

### Blocked Shots

Represents finishing attempts that were neutralized by the opponent before reaching the goal.

It provides evidence that the team reached the finishing stage.

A high number may also indicate difficulty in generating clear shooting lanes.

**Conceptual contribution:** Medium

---

### Corners

Represents complementary evidence of territorial presence and sustained pressure near the opponent’s goal.

Corners must have limited influence because they do not necessarily represent dangerous opportunities.

**Conceptual contribution:** Low to medium

---

## 3.7 Excluded Inputs

The following statistics must not be included directly in Offensive Volume.

### Expected Goals

Expected goals measure the quality of the opportunities created.

They belong primarily to the Chance Quality indicator.

Including expected goals directly would mix volume and quality.

---

### Goals

Goals represent the result and conversion of offensive actions.

They belong primarily to Finishing Efficiency.

Including goals would cause Offensive Volume to reward outcome rather than activity.

---

### Possession

Possession represents relative time with the ball.

It does not prove that the team transformed possession into offensive threat.

Possession may support other indicators, but should not directly determine Offensive Volume.

---

### Passes

Total passes do not indicate whether the team reached attacking or finishing situations.

They should not be treated as direct offensive-volume evidence.

---

## 3.8 Direction of Contribution

In the initial conceptual model:

* more shots should increase the score;
* more shots on target should increase the score;
* more blocked shots may increase the score, with limited influence;
* more corners may increase the score, with limited influence.

However, the relationship should not be interpreted as unlimited and linear.

Very high values should produce diminishing returns.

For example, the difference between 5 and 10 shots may be more meaningful than the difference between 25 and 30 shots.

---

## 3.9 Calculation Strategy

The definitive calculation has not yet been established.

The initial structure should follow this logic:

```text
normalized shots
+
normalized shots on target
+
normalized blocked shots
+
normalized corners
=
Offensive Volume score
```

Each input will receive a contribution coefficient according to its conceptual relevance.

The coefficients must be defined only after:

* distribution analysis;
* redundancy analysis;
* competition-level comparison;
* sensitivity testing;
* validation against match samples.

No definitive numerical coefficients are established in version `0.1`.

---

## 3.10 Normalization Strategy

The indicator should be normalized relative to the statistical distribution of the relevant competition and season.

The preferred strategy must prevent:

* extreme matches from dominating the scale;
* direct comparison of competitions with different statistical profiles;
* fixed thresholds from becoming outdated;
* excessive sensitivity to small changes.

Candidate methods include:

* percentile ranking;
* robust z-score;
* winsorized min-max scaling;
* hybrid percentile-based scaling.

The definitive method remains an open decision.

---

## 3.11 Output Range

The indicator must return a value between:

```text
0 and 100
```

Suggested interpretation:

| Range    | Interpretation               |
| -------- | ---------------------------- |
| `0–19`   | Very low offensive activity  |
| `20–39`  | Low offensive activity       |
| `40–59`  | Moderate offensive activity  |
| `60–79`  | High offensive activity      |
| `80–100` | Very high offensive activity |

These interpretation bands are provisional and require validation.

---

## 3.12 Availability Rules

The indicator must be marked as unavailable when:

* `shots` is missing;
* the match statistics endpoint does not provide sufficient offensive data;
* the source coverage is below the minimum accepted threshold;
* the input data is inconsistent;
* the match was not completed or the available data is partial.

Missing data must never be interpreted as zero.

Correct behavior:

```text
score: null
status: unavailable
```

Incorrect behavior:

```text
score: 0
status: available
```

A score of zero means extremely low observed performance.

Unavailable means insufficient evidence.

---

## 3.13 Confidence Rules

The indicator should return a confidence classification.

### High Confidence

* shots are available;
* shots on target are available;
* blocked shots are available;
* corners are available;
* data consistency checks pass.

### Medium Confidence

* shots are available;
* at least one complementary statistic is available;
* some secondary inputs are missing.

### Low Confidence

* only the primary input is available;
* coverage is incomplete but still usable.

### Unavailable

* shots are missing;
* the available values are inconsistent;
* coverage is below the minimum threshold.

---

## 3.14 Interaction With Other Indicators

Offensive Volume must not be interpreted in isolation.

It should be analyzed together with:

* Chance Quality;
* Finishing Precision;
* Finishing Efficiency;
* Shot Selection;
* Match Balance.

Examples:

### High Volume + High Chance Quality

Indicates sustained and dangerous offensive production.

### High Volume + Low Chance Quality

Indicates frequent attacking activity, but poor opportunity quality.

### Low Volume + High Chance Quality

Indicates limited offensive activity, but strong chance selection or creation.

### High Volume + Low Finishing Efficiency

Indicates frequent attacking production without equivalent conversion into goals.

The combined interpretation prevents the model from rewarding volume without quality.

---

## 3.15 Role Within the Creation Competency

Offensive Volume represents the quantitative component of the Creation competency.

It answers:

> **How often did the team reach the final stage of its attacking actions?**

It should not represent the complete Creation score.

The Creation competency must also consider:

* quality of the chances;
* accuracy of the threat;
* possibly progression and sustained pressure in future versions.

---

## 3.16 Limitations

The indicator does not directly measure:

* opportunity quality;
* tactical organization;
* attacking progression;
* spatial occupation;
* finishing efficiency;
* effectiveness of possession;
* quality of transitions;
* decision-making.

It may overvalue teams that attempt many low-quality shots when interpreted without complementary indicators.

Corners and blocked shots are indirect measures and must have controlled influence.

The indicator also depends on the reliability and consistency of the source data.

---

## 3.17 Validation Requirements

Before implementation is considered stable, the indicator must undergo:

### Distribution Analysis

Evaluate typical shot, shot-on-target, blocked-shot and corner distributions across competitions and seasons.

### Correlation Analysis

Identify redundancy between inputs.

### Sensitivity Analysis

Measure how much the score changes when each input changes.

### Match Case Studies

Compare the score with known high-volume and low-volume attacking performances.

### Cross-Competition Validation

Check whether the normalization behaves consistently in competitions with different playing styles.

### Expert Review

Verify whether the score matches the interpretation of analysts or informed observers.

---

## 3.18 Open Decisions

The following decisions remain unresolved:

* definitive normalization method;
* numerical contribution coefficients;
* treatment of blocked shots;
* maximum contribution of corners;
* diminishing-return function;
* minimum coverage threshold;
* interpretation bands;
* whether opponent-adjusted volume should be introduced;
* whether match state should influence the indicator;
* whether the indicator should later use possession-adjusted values.

---

## 3.19 Initial Conceptual Summary

```text
Indicator:
Offensive Volume

Measures:
Frequency of observable attacking activity

Primary Input:
Shots

Supporting Inputs:
Shots on Target
Blocked Shots
Corners

Does Not Measure:
Chance quality
Finishing efficiency
Tactical organization

Output:
0–100

Status:
Conceptually ready
Calculation pending empirical validation
```
