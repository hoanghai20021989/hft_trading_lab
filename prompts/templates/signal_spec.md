# Signal Specification Template

Use this template to document an atomic signal specification.
This is the output format expected from the specification agent.

---

## Signal Specification

**signal_id**: <!-- e.g., intrinsic.pressure.weighted_imbalance.age_size_interaction -->

**category**: <!-- intrinsic / extrinsic / regime / meta -->

**classification**: <!-- public / internal / restricted -->

**version**: <!-- 0.1.0 -->

**date**: <!-- YYYY-MM-DD -->

**author**: <!-- Name / alias -->

---

## 1. Mathematical Formulation

<!-- Provide a complete, unambiguous mathematical definition.
     Define every variable used. -->

**Signal formula**:

```
S_t = ...
```

**Variable definitions**:

| Variable | Type | Description |
|----------|------|-------------|
| `x` | float | ... |
| `y` | int | ... |

**Output**: <!-- scalar / vector / probability / categorical -->

**Output range**: <!-- e.g., [-1, 1], [0, ∞), {buy, sell, neutral} -->

---

## 2. Input Data Streams

| Stream | Message Types | Required Fields | Source |
|--------|--------------|-----------------|--------|
| Order book | add, modify, delete | price, qty, side, order_id | exchange feed |
| Trades | trade | price, qty, side, timestamp | exchange feed |
| External | snapshot | price | correlated instrument feed |

---

## 3. Parameters

| Parameter | Type | Default | Range | Sensitivity | Calibration Method |
|-----------|------|---------|-------|-------------|-------------------|
| `window` | int | 100 | [10, 1000] | medium | cross-val on IC |
| `decay` | float | 0.95 | [0.5, 0.999] | high | grid search |

---

## 4. State Management

**State variables**:

| Variable | Type | Size | Description |
|----------|------|------|-------------|
| `book` | dict | O(n levels) | Current limit order book |
| `trade_buffer` | deque | maxlen=window | Recent trade history |

**Memory footprint estimate**: <!-- e.g., ~50 KB per instrument -->

**Initialization**:
- On startup: <!-- e.g., subscribe to full book snapshot, then process deltas -->
- After disconnect: <!-- e.g., re-subscribe to full snapshot, discard buffer -->

---

## 5. Computation

**Pseudocode**:

```
on each market event:
    update_state(event)
    if event.type in [ADD, MODIFY, DELETE, TRADE]:
        signal = compute_signal(state)
        emit(signal)
```

**Complexity per tick**: <!-- O(1) / O(n) / O(n log n) -->

**Latency budget**: <!-- e.g., < 1 microsecond -->

**Vectorizable**: <!-- Yes / No -->

**Parallelizable**: <!-- Yes / No — describe if yes -->

---

## 6. Edge Cases

| Scenario | Expected Behavior |
|----------|------------------|
| Market open / auction | Emit NaN or zero until book is initialized |
| Empty book on one side | Emit NaN; do not trade |
| Trading halt | Freeze last value; flag as stale |
| Crossed book | Emit NaN; raise alert |
| Feed disconnect / reconnect | Re-initialize state; suppress signal for warm-up period |

---

## 7. Expected Behavior

**Sign convention**: Positive signal → expect upward price movement

**Typical magnitude**: <!-- e.g., range [-0.5, 0.5] in normal conditions -->

**Autocorrelation**: <!-- persistent (AR > 0) / mean-reverting (AR < 0) / near-zero -->

**Expected half-life**: <!-- e.g., ~10ms -->

**Correlation with existing signals**:

| Signal | Expected Correlation | Rationale |
|--------|---------------------|-----------|
| `intrinsic.pressure.raw_imbalance` | 0.6–0.8 | Shares book inputs |

---

## 8. Null Hypothesis

**H0**: <!-- e.g., IC(S, r_{+10ms}) = 0 -->

**Test statistic**: <!-- e.g., t-statistic on mean IC with Newey-West SE -->

**Significance threshold**: <!-- e.g., p < 0.01 after Benjamini-Hochberg correction -->

**Multiple comparison correction**: <!-- Benjamini-Hochberg / Bonferroni / Holm -->

**Minimum required sample**: <!-- e.g., 10,000 independent observations -->

---

## 9. Implementation Notes

<!-- Any additional notes for the developer -->

---

## 10. References

<!-- Any papers or internal documents relevant to this specification -->
