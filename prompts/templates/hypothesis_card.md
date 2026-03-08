# Hypothesis Card Template

Use this template for documenting research hypotheses.
This is the output format expected from the hypothesis agent.

---

## Hypothesis Card

**hypothesis_id**: <!-- e.g., H001 -->

**title**: <!-- Short, descriptive title -->

**classification**: <!-- public / internal / restricted -->

**created_date**: <!-- YYYY-MM-DD -->

**status**: <!-- open / in_progress / tested / closed -->

---

## Description

<!-- 2-3 sentences describing the hypothesis clearly and concisely. -->

---

## Microstructure Intuition

<!-- Why should this work? What market behavior or participant behavior does it exploit?
     Explain the economic rationale, not just the mathematical relationship. -->

---

## Parent Signals

<!-- Which existing signals does this hypothesis extend or build upon? -->

- `signal_id_1` — how this hypothesis relates
- `signal_id_2` — how this hypothesis relates

---

## Scoring

| Dimension | Score (1-5) | Rationale |
|-----------|-------------|-----------|
| Expected alpha | | |
| Novelty | | |
| Tractability | | |
| Data requirements | | |
| Decay risk (durability) | | |
| **Composite score** | | Weighted average |

**Scoring key**:
- Expected alpha: 5 = potentially large edge (>1 tick expected value)
- Novelty: 5 = not in any known literature or competing firm's arsenal
- Tractability: 5 = can be built and tested in < 1 week
- Data requirements: 5 = data already available in the lab
- Decay risk: 5 = highly durable, structural alpha unlikely to be arbitraged away

---

## Suggested Test

<!-- How would you validate this hypothesis in simulation?
     Be specific: what metric to measure, what sample period, what instruments,
     what statistical test to apply. -->

**Primary metric**: <!-- e.g., IC at +10ms horizon -->

**Sample period**: <!-- e.g., 2023-01-01 to 2023-12-31 -->

**Instruments**: <!-- e.g., NK225F, ES -->

**Statistical test**: <!-- e.g., t-test on mean IC with Newey-West SE, p < 0.01 -->

**Out-of-sample validation**: <!-- how to split data for OOS test -->

---

## Implementation Sketch

<!-- Brief pseudocode or algorithmic description, not full implementation -->

```
# High-level idea
```

---

## Risks & Concerns

<!-- What could make this hypothesis fail? What assumptions is it making? -->

- Risk 1:
- Risk 2:

---

## Related Work

<!-- Any known papers, models, or internal notes related to this hypothesis -->

---

## Decision Log

| Date | Decision | Rationale | By |
|------|----------|-----------|-----|
| | | | |
