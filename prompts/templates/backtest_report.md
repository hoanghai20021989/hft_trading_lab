# Backtest Report Template

Use this template to document backtest results for a signal.
This is the output format expected from the statistics agent.

---

## Backtest Report

**signal_id**: <!-- e.g., intrinsic.pressure.weighted_imbalance.age_size_interaction -->

**hypothesis_id**: <!-- e.g., H001 -->

**classification**: <!-- public / internal / restricted -->

**report_date**: <!-- YYYY-MM-DD -->

**analyst**: <!-- Name / alias -->

---

## Test Configuration

**period**: <!-- e.g., 2023-01-01 to 2023-12-31 -->

**train_period**: <!-- e.g., 2023-01-01 to 2023-09-30 -->

**validation_period**: <!-- e.g., 2023-10-01 to 2023-11-30 -->

**test_period**: <!-- e.g., 2023-12-01 to 2023-12-31 -->

**instrument**: <!-- e.g., NK225F -->

**exchange**: <!-- e.g., JPX -->

**data_frequency**: <!-- e.g., tick-by-tick -->

**total_observations**: <!-- e.g., 4,521,334 -->

---

## Signal Quality Metrics

### Information Coefficient

| Metric | Value |
|--------|-------|
| IC mean (in-sample) | |
| IC std (in-sample) | |
| IC IR (in-sample) | |
| IC mean (out-of-sample) | |
| IC IR (out-of-sample) | |

### Statistical Significance

| Metric | Value |
|--------|-------|
| t-statistic | |
| p-value (raw) | |
| p-value (corrected, BH) | |
| 95% CI lower | |
| 95% CI upper | |

### Hit Rate

| Horizon | Hit Rate | Significance |
|---------|----------|-------------|
| +1ms | | |
| +10ms | | |
| +100ms | | |
| +1s | | |

---

## Decay Profile

| Horizon | IC mean | IC IR | Notes |
|---------|---------|-------|-------|
| +1ms | | | |
| +10ms | | | |
| +100ms | | | |
| +1s | | | |
| +10s | | | |
| +60s | | | |

---

## Regime Breakdown

| Regime | IC mean | IC IR | N obs | Notes |
|--------|---------|-------|-------|-------|
| Low volatility | | | | |
| High volatility | | | | |
| Trending | | | | |
| Mean reverting | | | | |
| Morning session | | | | |
| Afternoon session | | | | |

---

## Cost-Adjusted Performance

**Assumed latency**: <!-- e.g., 50 microseconds -->

**Assumed transaction cost**: <!-- e.g., 0.5 ticks per round trip -->

| Metric | Gross | Net (cost-adjusted) |
|--------|-------|---------------------|
| Sharpe ratio | | |
| Max drawdown | | |
| P&L per trade (ticks) | | |
| Win rate | | |
| Profit factor | | |

---

## Parameter Sensitivity

<!-- Summary of how performance varies across the parameter grid.
     Flag if optimal parameters are at boundaries (sign of overfitting). -->

| Parameter | Optimal | Range tested | Performance surface | Boundary hit? |
|-----------|---------|--------------|---------------------|---------------|
| | | | smooth / jagged | Yes / No |

---

## Overfit Risk Assessment

**Robustness score**: <!-- 1-5 -->

**Overfit risk**: <!-- low / medium / high -->

**Red flags**:
- [ ] Signal works only in one regime
- [ ] Performance driven by < 5% of observations
- [ ] Optimal parameters at boundary of search range
- [ ] In-sample IC >> out-of-sample IC
- [ ] Performance degrades monotonically with latency

**Notes**: <!-- Additional commentary -->

---

## Recommendation

**Decision**: <!-- pursue / investigate_further / discard -->

**Rationale**: <!-- 2-3 sentences -->

**Next steps** (if investigate_further):
1.
2.

**Implementation priority** (if pursue): <!-- high / medium / low -->

**Estimated development effort**: <!-- e.g., 2 weeks -->

**Expected P&L contribution**: <!-- e.g., $X/day at $Y capacity -->

---

## Appendix

### A. Full Parameter Table

| Parameter | Value used | Calibration method |
|-----------|------------|-------------------|
| | | |

### B. Figures

<!-- Reference figures saved in results/ directory -->

- `decay_profile_{signal_id}.pdf`
- `regime_heatmap_{signal_id}.pdf`
- `pnl_curve_{signal_id}.pdf`
- `parameter_surface_{signal_id}.pdf`

### C. Code Reference

**Simulation code**: `projects/{project}/code/signal_sim_{hypothesis_id}.py`

**Data used**: <!-- file paths or data description -->
