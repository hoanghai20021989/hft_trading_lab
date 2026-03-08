# Research Note Template

Internal research note. Classification tag required on every section containing restricted content.

---

# [TITLE]

**Classification**: <!-- [CLASSIFICATION: public/internal/restricted] -->

**Date**: <!-- YYYY-MM-DD -->

**Author(s)**: <!-- Name / alias -->

**Signal IDs**: <!-- comma-separated list -->

**Related model(s)**: <!-- model names -->

**Hypothesis ID**: <!-- e.g., H001 -->

**Status**: <!-- draft / review / final -->

---

## Executive Summary

<!-- 3-5 sentences. Answer: What did we test? What did we find? Should we implement it?
     Be specific with numbers. -->

---

## Hypothesis

<!-- What microstructure effect are we exploiting?
     What is the economic intuition? Who is on the other side of this trade? -->

**Effect exploited**:

**Intuition**:

**Counterparty behavior being exploited**:

---

## Signal Specification

<!-- [CLASSIFICATION: restricted] if applicable -->

**Formal definition**:

```
S_t = ...
```

**Key parameters**:

| Parameter | Value | Description |
|-----------|-------|-------------|
| | | |

**Reference**: `projects/{project}/spec_{hypothesis_id}.md`

---

## Results

<!-- [CLASSIFICATION: internal] or [CLASSIFICATION: restricted] if applicable -->

### IC Summary

| Period | IC mean | IC IR | t-stat | p-value |
|--------|---------|-------|--------|---------|
| In-sample | | | | |
| Out-of-sample | | | | |

### Decay Profile

| Horizon | IC |
|---------|----|
| +1ms | |
| +10ms | |
| +100ms | |
| +1s | |
| +10s | |
| +60s | |

### Regime Breakdown

| Regime | IC | IC IR |
|--------|----|-------|
| Low vol | | |
| High vol | | |
| Trending | | |
| Mean reverting | | |

### Cost-Adjusted Performance

| Metric | Value |
|--------|-------|
| Net Sharpe | |
| Max drawdown | |
| P&L per trade | |

### Key Figures

<!-- Reference figure files -->

---

## Risk Assessment

<!-- [CLASSIFICATION: internal] -->

### Failure Modes

| Scenario | Likelihood | Impact |
|----------|------------|--------|
| | | |

### Capacity Estimate

**Estimated daily capacity**: <!-- $X before alpha decay -->

**Confidence**: <!-- low / medium / high -->

### Adversarial Risk

**Detectability**: <!-- How visible is this signal to competitors? -->

**Time to decay**: <!-- Estimated months before crowded out -->

**Counter-strategies**: <!-- What would a competitor do? -->

---

## Recommendation

**Decision**: <!-- Implement / Further research / Discard -->

<!-- If Implement: -->

**Priority**: <!-- high / medium / low -->

**Development effort**: <!-- e.g., 2 engineer-weeks -->

**Expected P&L contribution**: <!-- $X/day -->

**Dependencies**: <!-- What must be built first? -->

<!-- If Further research: -->

**Open questions**:
1.
2.

**Suggested next experiments**:
1.
2.

<!-- If Discard: -->

**Reason**: <!-- Why are we not pursuing this? -->

---

## Appendix

### A. Full Parameter Table

| Parameter | Default | Range | Optimal | Calibration |
|-----------|---------|-------|---------|-------------|
| | | | | |

### B. Additional Figures

<!-- List figures in results/ directory -->

### C. Code

- Simulation: `projects/{project}/code/signal_sim_{hypothesis_id}.py`
- Statistics: `projects/{project}/results/stats_{hypothesis_id}.yaml`
- Adversarial: `projects/{project}/results/adversarial_{hypothesis_id}.md`
