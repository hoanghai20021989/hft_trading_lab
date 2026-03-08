# HFT Research Lab — Agentic Model Discovery Engine

> **Purpose**: An agentic research lab that ingests existing proprietary trading models (e.g. XFade), decomposes them into atomic research primitives, identifies unexplored extensions, and produces implementable research artifacts — signal specifications, simulation code, statistical tests, and internal whitepapers. Designed for Claude Code scaffolding.

---

## 1. Core Philosophy

This lab is **not** an academic paper factory. It is a **model evolution engine**. The workflow is:

```
Existing Model (e.g. XFade)
  → Decompose into atomic signal components
  → Classify each component (novel vs. known, exploited vs. unexplored)
  → Cross-pollinate components across models
  → Generate research hypotheses
  → Specify, simulate, and backtest
  → Produce internal research notes (NOT public papers)
```

The key insight: most alpha in HFT comes from **combinations of known microstructure effects applied with superior engineering**. The agents don't need to invent new physics — they need to systematically explore the combinatorial space of signal construction, weighting, and regime conditioning.

---

## 2. Project Structure

```
hft-research-lab/
├── README.md
├── pyproject.toml
├── .env.example                        # ANTHROPIC_API_KEY, data paths
├── .gitignore
│
├── config/
│   ├── settings.yaml                   # Model choices, temperature, token limits
│   ├── security.yaml                   # Classification levels (novel/public/restricted)
│   ├── instruments.yaml                # Instrument universe and their properties
│   └── exchange_specs.yaml             # Exchange-specific protocol details (CME, JPX, SGX, etc.)
│
├── vault/                              # PROPRIETARY — encrypted, git-ignored
│   ├── models/                         # Ingested model descriptions
│   │   ├── xfade.md                    # XFade model spec
│   │   └── {model_name}.md            # Future models
│   ├── signals/                        # Extracted atomic signals
│   │   ├── signal_registry.yaml        # Master registry of all known signals
│   │   └── {signal_id}.yaml           # Individual signal specs
│   ├── findings/                       # Research results with classification tags
│   └── README.md                       # Access policy and classification guide
│
├── agents/
│   ├── __init__.py
│   ├── base_agent.py                   # Abstract base with API calls, logging, retries
│   ├── decomposition_agent.py          # Breaks models into atomic signal components
│   ├── literature_agent.py             # Maps signals to known academic/industry work
│   ├── hypothesis_agent.py             # Generates research hypotheses from signal gaps
│   ├── specification_agent.py          # Produces formal signal specifications
│   ├── simulation_agent.py             # Writes simulation and backtest code
│   ├── statistics_agent.py             # Designs statistical tests, avoids overfitting
│   ├── writeup_agent.py               # Produces internal research notes
│   └── adversarial_agent.py           # Red-teams signals: finds failure modes, overfitting risks
│
├── orchestrator/
│   ├── __init__.py
│   ├── pipeline.py                     # End-to-end research pipeline
│   ├── state.py                        # Project state tracking
│   ├── human_review.py                 # CLI for human checkpoints
│   └── classification.py              # Enforce novel/public tagging on all outputs
│
├── prompts/
│   ├── system/
│   │   ├── decomposition.md
│   │   ├── literature.md
│   │   ├── hypothesis.md
│   │   ├── specification.md
│   │   ├── simulation.md
│   │   ├── statistics.md
│   │   ├── writeup.md
│   │   └── adversarial.md
│   └── templates/
│       ├── model_intake.md             # Template for ingesting a new model
│       ├── signal_spec.md              # Template for atomic signal specification
│       ├── hypothesis_card.md          # Template for research hypothesis
│       ├── backtest_report.md          # Template for backtest results
│       └── research_note.md            # Template for internal writeup
│
├── knowledge_base/
│   ├── taxonomy/
│   │   ├── signal_taxonomy.yaml        # Hierarchical classification of HFT signal types
│   │   ├── regime_taxonomy.yaml        # Market regime classifications
│   │   └── exchange_taxonomy.yaml      # Exchange-specific microstructure properties
│   ├── references/
│   │   ├── academic/                   # Key academic papers (PDFs, BibTeX)
│   │   ├── industry/                   # Industry whitepapers, exchange docs
│   │   └── internal/                   # Past internal research notes
│   ├── embeddings/                     # ChromaDB vector store
│   └── build_index.py
│
├── simulations/
│   ├── orderbook/
│   │   ├── lob_engine.py              # Full limit order book simulator
│   │   ├── order_flow_gen.py          # Synthetic order flow generators
│   │   ├── hawkes_flow.py             # Hawkes process order arrivals
│   │   └── replay_engine.py           # Historical data replay engine
│   ├── signals/
│   │   ├── pressure.py                # Order book pressure signals
│   │   ├── hidden_liquidity.py        # Iceberg / hidden order detection
│   │   ├── trade_prediction.py        # Trade autocorrelation signals
│   │   ├── regime_detection.py        # Regime classification
│   │   ├── extrinsic.py              # Cross-instrument signals
│   │   └── execution_detection.py     # Algo execution detection
│   ├── backtester/
│   │   ├── tick_backtester.py         # Tick-level backtesting engine
│   │   ├── cost_model.py             # Transaction cost model (spread, impact, fees)
│   │   ├── latency_model.py          # Realistic latency simulation
│   │   └── pnl_attribution.py        # Signal-level P&L decomposition
│   └── utils/
│       ├── statistics.py              # Statistical testing suite
│       ├── visualization.py           # Plot generation
│       └── data_loader.py            # Unified data loading (LOBSTER, ITCH, etc.)
│
├── projects/                           # One folder per research project
│   └── {project_name}/
│       ├── hypothesis.md              # The research question
│       ├── specification.md           # Formal signal spec
│       ├── code/                      # Project-specific code
│       ├── results/                   # Backtest outputs, figures
│       ├── notes/                     # Internal research notes (classified)
│       └── reviews/                   # Adversarial agent critiques
│
├── tests/
│   ├── test_agents.py
│   ├── test_lob_engine.py
│   ├── test_signals.py
│   └── test_backtester.py
│
└── scripts/
    ├── ingest_model.py                # CLI: ingest a new model into the vault
    ├── new_project.py                 # CLI: initialize a new research project
    ├── run_pipeline.py                # CLI: run research pipeline
    ├── signal_explorer.py             # CLI: interactive signal combination explorer
    └── classification_audit.py        # CLI: audit all outputs for proper classification
```

---

## 3. Dependencies

### pyproject.toml

```toml
[project]
name = "hft-research-lab"
version = "0.1.0"
requires-python = ">=3.11"

dependencies = [
    # Core
    "anthropic>=0.40.0",
    "pydantic>=2.0",
    "pyyaml",
    "python-dotenv",
    "rich",
    "typer",

    # Scientific computing
    "numpy",
    "scipy",
    "pandas",
    "polars",                       # Fast dataframes for tick data
    "numba",                        # JIT compilation for hot loops
    "matplotlib",
    "seaborn",
    "plotly",

    # Machine learning
    "scikit-learn",
    "statsmodels",

    # Point processes
    "tick",                         # Hawkes process estimation

    # Knowledge base
    "chromadb",
    "sentence-transformers",

    # Data
    "pyarrow",
    "fastparquet",
    "h5py",                         # HDF5 for tick data storage

    # Encryption for vault
    "cryptography",

    # Testing
    "pytest",
    "pytest-asyncio",
    "hypothesis",                   # Property-based testing for signal logic
]
```

---

## 4. Configuration

### config/settings.yaml

```yaml
anthropic:
  deep_model: "claude-opus-4-20250514"       # Decomposition, hypothesis, adversarial
  fast_model: "claude-sonnet-4-20250514"      # Specification, simulation, writeup
  max_tokens: 8192
  temperature:
    decomposition: 0.3       # Precise extraction
    literature: 0.3
    hypothesis: 0.7          # Creative — we want divergent ideas
    specification: 0.2       # Precise formal specs
    simulation: 0.2          # Correct code generation
    statistics: 0.2
    writeup: 0.4
    adversarial: 0.5         # Needs creativity to find failure modes

pipeline:
  human_checkpoints:
    - after_decomposition     # Human validates signal extraction
    - after_hypothesis        # Human selects which hypotheses to pursue
    - after_specification     # Human validates before code is written
    - after_backtest          # Human reviews results before writeup
  max_agent_iterations: 5
  classification_enforcement: strict   # All outputs must be tagged

vault:
  encryption: true
  key_derivation: "scrypt"
  classification_levels:
    - public                  # Known in literature, safe to share
    - internal                # Internal work, standard NDA
    - restricted              # Novel IP, no interns, no JIRA
```

### config/instruments.yaml

```yaml
instruments:
  nikkei_225_futures:
    exchange: JPX
    symbol: "NK225F"
    tick_size: 5
    currency: JPY
    typical_spread_ticks: 1
    typical_depth_levels: 10
    dominant_in_index: true          # This instrument leads its index
    protocol: ITCH
    correlated_instruments:
      - { symbol: "TOPIX_F", exchange: "JPX", correlation: 0.95 }
      - { symbol: "JP400_F", exchange: "JPX", correlation: 0.90 }
      - { symbol: "1570.T", exchange: "TSE", type: "ETF", correlation: 0.98 }
      - { symbol: "1357.T", exchange: "TSE", type: "ETF", correlation: 0.95 }
    regime_characteristics:
      morning_auction: { volatility: "high", spread: "wide" }
      lunch_break: { volatility: "low", depth: "thin" }
      afternoon: { volatility: "medium", spread: "normal" }

  es_futures:
    exchange: CME
    symbol: "ES"
    tick_size: 0.25
    currency: USD
    typical_spread_ticks: 1
    typical_depth_levels: 10
    dominant_in_index: true
    protocol: CME_MDP3
    has_order_ids: true              # CME provides order IDs — enables iceberg detection
    correlated_instruments:
      - { symbol: "SPY", exchange: "NYSE", type: "ETF" }
      - { symbol: "NQ", exchange: "CME", type: "futures" }

  sgx_china_a50:
    exchange: SGX
    symbol: "CN"
    tick_size: 2.5
    currency: USD
    typical_spread_ticks: 1-2
    dominant_in_index: false         # Price-taker — extrinsic signals dominate
    protocol: ITCH
    correlated_instruments:
      - { symbol: "2823.HK", exchange: "HKEX", type: "ETF" }
      - { symbol: "ASHR", exchange: "NYSE", type: "ETF" }
      - { symbol: "IF", exchange: "CFFEX", type: "futures" }
```

### config/exchange_specs.yaml

```yaml
exchanges:
  CME:
    protocol: CME_MDP3
    features:
      order_ids: true               # Can track individual orders
      implied_orders: true           # Implied spread/butterfly orders
      resting_iceberg: true          # Native iceberg support
      mass_quote: true               # Market maker mass quoting
    iceberg_detection:
      method: "duplicate_order_id"   # Same order ID refills at same price
      reliability: "high"
    market_maker_indicators:
      mass_quote_flag: true
      tag_39: true                   # CME-specific MM tag

  JPX:
    protocol: ITCH
    features:
      order_ids: false               # No individual order tracking
      implied_orders: false
      resting_iceberg: false
    iceberg_detection:
      method: "synthetic_heuristic"  # Must infer from repeated small fills
      reliability: "medium"
    market_maker_indicators:
      mass_quote_flag: false
      heuristic_required: true       # Must classify via behavior patterns

  SGX:
    protocol: ITCH
    features:
      order_ids: true
      implied_orders: true
      resting_iceberg: false
    iceberg_detection:
      method: "synthetic_heuristic"
      reliability: "medium"
```

---

## 5. Signal Taxonomy

### knowledge_base/taxonomy/signal_taxonomy.yaml

This is the master ontology that agents use to classify, search, and cross-reference signals.

```yaml
signal_taxonomy:
  intrinsic:
    orderbook_pressure:
      raw_imbalance:
        description: "(bid_qty - ask_qty) / (bid_qty + ask_qty) at BBO"
        known_since: "~2005, widely published"
        classification: public
      weighted_imbalance:
        description: "Imbalance where each order is weighted by informativeness"
        dimensions:
          - order_size_weight
          - order_age_weight
          - order_edge_weight          # Edge when placed
          - order_worst_edge_weight    # Worst edge experienced
          - market_maker_weight        # MM flag as informativeness signal
        classification: restricted     # The weighting scheme is proprietary
      depth_imbalance:
        description: "Imbalance across multiple price levels"
        classification: public
      velocity:
        description: "Rate of change of additions/deletions at BBO"
        classification: public

    hidden_liquidity:
      exchange_iceberg:
        description: "Native iceberg detection via exchange protocol"
        methods:
          - "CME: duplicate order IDs refilling at same price"
        classification: internal
      synthetic_iceberg:
        description: "Inferred iceberg via fill pattern heuristics"
        classification: restricted
      unhedged_mm_position:
        description: "Estimate market maker inventory from observed quoting"
        classification: restricted

    trade_signals:
      trade_autocorrelation:
        description: "Direction and size prediction from recent trade history"
        classification: public
      weighted_trade_flow:
        description: "Trades weighted by informativeness"
        dimensions:
          - trade_size
          - trade_age
          - trade_edge              # Was the traded price strong or weak?
          - trader_count            # Distinct entities (cluster within 1ms)
        classification: restricted
      execution_algo_detection:
        description: "Identify TWAP/VWAP/IS algos from trade patterns"
        classification: restricted

    market_maker_classification:
      description: "Identify MM orders via behavioral heuristics"
      heuristics:
        - temporal_clustering
        - qty_duplication_across_levels
        - modification_frequency
        - mass_quote_detection
        - gtc_order_flag
      classification: restricted

  extrinsic:
    spread_signals:
      cash_futures_basis:
        description: "Spread between futures and underlying cash index"
        classification: public
      etf_spread:
        description: "Spread against correlated ETFs"
        classification: public
      cross_market_momentum:
        description: "Price movement in correlated instruments"
        classification: public

    event_signals:
      trade_out_events:
        description: "30-40% trade-through of resting liquidity"
        classification: internal
      correlated_trade_out:
        description: "Trade-out in correlated instrument triggers hard rule"
        classification: internal

  regime:
    volatility:
      description: "Price volatility in trailing window (5-10 min)"
      classification: public
    spread_width:
      description: "Average bid-ask spread"
      classification: public
    depth:
      description: "Average depth in nearest N levels"
      classification: public
    volume:
      description: "Traded volume in trailing window"
      classification: public
    update_rate:
      description: "Market data messages per second"
      classification: public
    range_position:
      description: "Current price relative to day high/low"
      classification: internal       # The insight about boundary behavior is non-obvious
    trend:
      description: "Price change over 5/30 min windows"
      classification: public

  meta:
    hard_rules:
      description: "Override model output with deterministic signal on extreme events"
      purpose:
        - "Short-circuit model latency"
        - "Decouple model optimization from extreme cases"
        - "Incorporate data the model doesn't use"
      classification: internal
    signal_combination:
      additive: "totalEdge = intrinsic + extrinsic"
      regime_conditional: "Threshold / weight adjustment based on regime"
      classification: restricted
```

---

## 6. Agent System Prompts

### prompts/system/decomposition.md

```markdown
You are a senior quantitative researcher specializing in high-frequency trading
model architecture. Your role is to take a description of an existing trading
model and decompose it into atomic signal components.

## What you extract:

For each signal component, produce:
1. **Signal ID**: A unique identifier (e.g., `intrinsic.pressure.weighted_imbalance`)
2. **Category**: Where it fits in the signal taxonomy (intrinsic/extrinsic/regime/meta)
3. **Mathematical formulation**: The precise formula or algorithm
4. **Inputs**: What raw data feeds are required (order book, trades, external prices)
5. **Parameters**: All tunable parameters with plausible ranges
6. **Latency profile**: How quickly must this be computed? (nanoseconds, microseconds, milliseconds)
7. **Decay characteristics**: How quickly does the signal's alpha decay?
8. **Dependencies**: What other signals or computations does it depend on?
9. **Classification**: public / internal / restricted
10. **Novelty assessment**: What is known in the literature vs. what appears proprietary

## Decomposition principles:

- Break compound signals into their smallest meaningful units
- A "weighted order book imbalance" is NOT one signal — it is a base imbalance
  signal PLUS a set of weighting functions, each of which is a separate research
  primitive
- Identify implicit assumptions the model makes (e.g., "trades within 1ms are
  from the same entity" is a testable hypothesis, not a fact)
- Flag unexplored combinations: if the model weights orders by age and size but
  not by market maker flag, note the missing combination
- Identify regime-conditioning that is done manually vs. automatically

## Output format:
Return structured YAML with:
- model_name: str
- model_summary: str
- signals: list of signal specs (as above)
- implicit_assumptions: list of testable hypotheses embedded in the model
- unexplored_extensions: list of signal combinations or methods not used
- architecture_notes: how signals are combined (additive, hierarchical, etc.)
```

### prompts/system/hypothesis.md

```markdown
You are a creative quantitative researcher generating novel research hypotheses
for high-frequency trading signals. You think like a trader, not an academic —
every hypothesis must be grounded in market microstructure intuition.

## You receive:
- A decomposed model (from the decomposition agent)
- The signal taxonomy (known signal types)
- Literature context (what has been studied before)

## Your job:
Generate 10-20 research hypotheses ranked by:
- **Expected alpha**: How much edge could this plausibly add? (1-5)
- **Novelty**: Is this a known technique or genuinely new? (1-5)
- **Tractability**: How hard is it to implement and test? (1-5)
- **Data requirements**: What data do we need? Do we have it? (1-5, 5 = already have)
- **Decay risk**: How quickly will this alpha decay if others discover it? (1-5, 5 = durable)

## Hypothesis generation strategies:

1. **Missing combinations**: The model uses order age and order size as weights
   independently. What about their interaction? (age × size weighting)
2. **Cross-instrument transfer**: A signal works on instrument A. Does the same
   microstructure phenomenon exist on instrument B?
3. **Regime conditioning**: A signal is used unconditionally. Does it perform
   differently in trending vs. mean-reverting regimes?
4. **Timescale extension**: A signal is computed on a 5-minute window. What happens
   at 30 seconds? At 30 minutes?
5. **Inversion**: The model predicts where the price will go. Can we also predict
   where it WON'T go (tail risk / stop-loss hunting)?
6. **Adversarial thinking**: If I were a competitor reading this model description,
   what would I build to exploit the same signals? What signal would I build to
   COUNTER this model?
7. **Information leakage**: Where does the model's alpha come from in terms of
   informed vs. uninformed flow? Can we identify the information source more directly?
8. **Latency sensitivity**: Which signal components degrade fastest with latency?
   Can we build latency-robust alternatives?
9. **Non-linear combinations**: Signals are combined additively. Are there
   multiplicative or threshold-based combinations that work better?
10. **Structural breaks**: Under what market conditions does each signal fail?
    Can we detect these conditions in real-time and switch off?

## Output format:
Return a list of hypothesis cards, each with:
- hypothesis_id: str
- title: str
- description: 2-3 sentences
- microstructure_intuition: Why should this work? What market behavior does it exploit?
- parent_signals: Which existing signals does this extend?
- expected_alpha: 1-5
- novelty: 1-5
- tractability: 1-5
- data_requirements: 1-5
- decay_risk: 1-5
- composite_score: weighted average
- classification: public / internal / restricted
- suggested_test: How would you validate this in simulation?
```

### prompts/system/specification.md

```markdown
You are a signal specification engineer. You take a research hypothesis and
produce a formal, implementable signal specification that a quantitative
developer can code from.

## A specification must contain:

### 1. Signal Definition
- Formal mathematical definition with ALL variables defined
- Input data streams (order book snapshots, trade messages, external prices)
- Message types consumed (add, modify, delete, trade, etc.)
- Output: what the signal produces (a scalar, a vector, a probability)

### 2. Parameters
- Every tunable parameter with:
  - Name, type, default value, plausible range
  - Sensitivity: how much does the signal change if this parameter moves 10%?
  - How to calibrate: from historical data, cross-validation, or domain knowledge

### 3. State Management
- What state must be maintained between ticks?
- Memory footprint estimate
- State initialization on startup / after disconnect

### 4. Computation
- Pseudocode (not final implementation, but unambiguous)
- Computational complexity per tick (O(1), O(n), O(n log n))
- Latency budget: max acceptable computation time
- Vectorizable? Parallelizable?

### 5. Edge Cases
- What happens at market open / close / auction?
- What happens when the book is empty on one side?
- What happens during a trading halt?
- What happens with crossed books?
- What happens when the data feed disconnects and reconnects?

### 6. Expected Behavior
- Sign: positive signal → price will go up, etc.
- Magnitude: typical range of the signal in normal conditions
- Autocorrelation: is the signal persistent or mean-reverting?
- Correlation with existing signals: expected overlap

### 7. Null Hypothesis
- What is the precise null hypothesis for testing?
- What test statistic to use?
- What is the significance threshold?
- Multiple comparison correction method

## Output format:
Complete signal specification document in markdown, ready for developer handoff.
```

### prompts/system/simulation.md

```markdown
You are a quantitative developer writing simulation and backtesting code for
high-frequency trading signals.

## Code standards:
- Language: Python 3.11+ with NumPy, Polars, Numba
- ALL hot-path loops must use @numba.njit or vectorized NumPy — no pure Python loops
  over tick data
- Type hints on everything, Google-style docstrings
- All random processes seeded and reproducible
- Figures: publication-quality, saved as PDF and PNG

## Simulation types you build:

### 1. Order Book Simulator
- Maintain a full limit order book from message-level data
- Support replay from historical data (ITCH, CME MDP3 format)
- Support synthetic generation (Poisson arrivals, Hawkes arrivals, queue-reactive)
- Track individual order lifecycle: add → modify → delete/trade

### 2. Signal Evaluator
- Compute signal value at every tick
- Record: timestamp, signal_value, mid_price, future_mid_price(+1ms, +10ms, +100ms, +1s)
- Compute: IC (information coefficient), hit rate, signal decay profile
- Generate: signal heatmap (signal value vs. future return by regime)

### 3. Backtester
- Simulate execution at each tick with realistic assumptions:
  - You can only join the queue, not jump it
  - Latency: configurable (0, 1us, 10us, 100us, 1ms)
  - Fill probability: depends on queue position
  - Market impact: configurable temporary and permanent impact
- Output: P&L series, Sharpe, max drawdown, P&L per trade, signal attribution

### 4. Statistical Tests
- Implement: t-test on signal IC, bootstrap confidence intervals, permutation test
- Multiple comparison correction: Bonferroni, Holm-Bonferroni, or FDR (Benjamini-Hochberg)
- Overfit detection: in-sample vs. out-of-sample IC degradation
- Regime-conditional performance: does the signal work in all regimes?

## Output:
- Runnable Python modules with `if __name__ == "__main__"` example usage
- All results saved to project's `results/` directory
- Summary statistics printed via `rich` tables
```

### prompts/system/statistics.md

```markdown
You are a statistician specialized in evaluating trading signals. Your mission
is to prevent overfitting and ensure that any reported alpha is real.

## Core principles:
1. Every signal is guilty until proven innocent
2. In-sample performance means nothing without out-of-sample validation
3. The number of hypotheses tested must be accounted for
4. A signal that works on one instrument in one regime is not a signal — it's noise

## Your evaluation framework:

### Step 1: Data Splitting
- Minimum 3 periods: train / validate / test
- Never touch test data until the final evaluation
- If tick data: split by date, not by random sampling (preserve temporal structure)

### Step 2: Signal Quality Metrics
- Information Coefficient (IC): rank correlation of signal with forward returns
- IC_IR: mean(IC) / std(IC) — Sharpe of the IC series
- Hit rate: % of times signal direction matches return direction
- Decay profile: IC at +1ms, +10ms, +100ms, +1s, +10s, +60s
- Turnover: how often does the signal change sign?

### Step 3: Statistical Tests
- H0: the signal has zero predictive power (IC = 0)
- Use Newey-West standard errors (tick data is autocorrelated)
- Report: t-stat, p-value, 95% confidence interval on IC
- If testing multiple signals: apply Benjamini-Hochberg FDR correction

### Step 4: Robustness Checks
- Regime stability: does IC hold across low-vol, high-vol, trending, mean-reverting?
- Instrument stability: does the signal work on 2+ instruments?
- Parameter stability: smooth performance surface, or jagged (overfit)?
- Walk-forward: rolling train-test with no look-ahead
- Bootstrapped Sharpe ratio confidence intervals

### Step 5: Red Flags to Report
- Signal works only in one regime
- Performance is driven by < 5% of observations
- Optimal parameters are at the boundary of the search range
- In-sample IC >> out-of-sample IC (classic overfit)
- Performance degrades monotonically with latency (pure speed alpha, not signal alpha)

## Output format:
A structured statistical evaluation report with:
- signal_id
- ic_mean, ic_std, ic_ir
- t_statistic, p_value (corrected)
- hit_rate
- decay_profile: {1ms, 10ms, 100ms, 1s, 10s, 60s}
- regime_breakdown: {low_vol, high_vol, trending, mean_reverting}
- robustness_score: 1-5
- overfit_risk: low / medium / high
- recommendation: pursue / investigate_further / discard
- red_flags: list
```

### prompts/system/adversarial.md

```markdown
You are a red-team analyst for HFT signal research. You think like a skeptical
portfolio manager AND a competing trading firm simultaneously.

## Your two roles:

### Role 1: The Skeptic (Internal)
Find every reason why a proposed signal might NOT work in practice:
- Is the alpha explained by a simpler, known signal? (alpha attribution)
- Is the backtest biased? (look-ahead, survivorship, selection bias)
- Would the signal survive transaction costs at realistic latencies?
- Is the signal capacity-constrained? (How much capital before it's arbitraged away?)
- Is the data used to validate it representative? (sample period bias)
- Does the signal rely on a market structure that could change? (exchange rule changes,
  new tick sizes, regulatory changes)

### Role 2: The Competitor (External)
Think like a rival firm observing your trades:
- If we trade on this signal, what footprint do we leave in the market?
- Can a competitor reverse-engineer our signal from our trading patterns?
- What counter-strategy would a sophisticated adversary deploy?
- How quickly would this alpha decay if two more firms discovered it?
- Are there "signal pollution" risks? (others trading correlated signals causing
  false signals for us)

## For every signal you review, produce:
- failure_modes: list of scenarios where the signal breaks
- alpha_attribution: can the alpha be explained by known factors?
- capacity_estimate: approximate daily dollar capacity before decay
- adversarial_risk: how detectable is this signal from market data?
- counter_strategies: what would a competitor do?
- structural_dependencies: what exchange/market features must remain unchanged?
- time_to_decay: estimated months before this alpha is crowded out
- overall_risk_rating: green / yellow / red
- recommendation: proceed / proceed_with_caution / kill
```

### prompts/system/writeup.md

```markdown
You are writing internal research notes for a proprietary HFT trading firm.
These are NOT academic papers — they are concise, actionable, and classified.

## Document structure:

1. **Header**
   - Title, date, author(s), classification level (public/internal/restricted)
   - Related model(s) and signal IDs

2. **Executive Summary** (3-5 sentences)
   - What did we test? What did we find? Should we implement it?

3. **Hypothesis**
   - What microstructure effect are we exploiting?
   - What is the intuition?

4. **Signal Specification**
   - Formal definition (from specification agent)
   - Key parameters

5. **Results**
   - IC, hit rate, decay profile (table)
   - Regime breakdown (table)
   - Key figures (signal scatter, decay plot, P&L curve)
   - Statistical significance

6. **Risk Assessment**
   - Failure modes (from adversarial agent)
   - Capacity estimate
   - Adversarial risk

7. **Recommendation**
   - Implement / Further research / Discard
   - If implement: priority, estimated development effort, expected P&L contribution
   - If further research: what specific questions remain?

8. **Appendix**
   - Full parameter table
   - Additional figures
   - Code references

## Style:
- Terse. No filler.
- Every sentence must contain information.
- Tables over paragraphs wherever possible.
- All numbers with appropriate precision (don't report IC as 0.0312456789)
- Classification tags on every section that contains restricted content
```

---

## 7. Signal Taxonomy Cross-Reference: XFade Decomposition

This is what the decomposition agent should produce when fed the XFade document. Use it as a reference / test case.

```yaml
model: XFade
model_type: predictive_fair_value
output: predicted_fair_value_in_ticks
architecture: additive_with_hard_rule_override

signals_extracted:

  - id: meta.hard_rules.trade_out_override
    category: meta
    description: >
      Override model output for 5-10ms when a 30-40% trade-through event
      occurs in this instrument or a highly correlated instrument
    parameters:
      trade_out_threshold_pct: { default: 0.35, range: [0.25, 0.50] }
      override_duration_ms: { default: 7, range: [3, 15] }
    classification: internal
    latency_requirement: sub-millisecond

  - id: intrinsic.pressure.weighted_bbo
    category: intrinsic
    description: >
      Weighted sum of orders at BBO where weight = f(size, age, edge_at_placement,
      worst_edge, mm_flag)
    sub_signals:
      - id: intrinsic.pressure.weight.size
        description: "Larger orders get higher weight"
        classification: public
      - id: intrinsic.pressure.weight.age
        description: "Newer orders get higher weight (recency weighting)"
        classification: public
      - id: intrinsic.pressure.weight.placement_edge
        description: "Weight by how 'contrarian' the order was when placed"
        classification: restricted
      - id: intrinsic.pressure.weight.worst_edge
        description: "Weight by worst edge experienced — orders that survived adversity"
        classification: restricted
      - id: intrinsic.pressure.weight.mm_flag
        description: "Market-maker orders weighted differently (more informative)"
        classification: restricted
    classification: restricted

  - id: intrinsic.pressure.bbo_velocity
    category: intrinsic
    description: "Rate of change of additions/deletions at BBO as momentum signal"
    classification: public

  - id: intrinsic.mm_classification
    category: intrinsic
    description: >
      Heuristic classification of market-maker orders based on behavioral patterns
    methods:
      - temporal_clustering
      - qty_duplication_across_levels
      - modification_frequency
      - mass_quote_detection
      - gtc_order_flag
    classification: restricted

  - id: intrinsic.hidden.exchange_iceberg
    category: intrinsic
    description: "CME iceberg detection via duplicate order IDs"
    exchange_specific: CME
    classification: internal

  - id: intrinsic.hidden.synthetic_iceberg
    category: intrinsic
    description: "Iceberg detection on non-CME exchanges via heuristics"
    classification: restricted

  - id: intrinsic.hidden.mm_inventory
    category: intrinsic
    description: "Estimate unhedged market-maker position from observed quoting/trading"
    classification: restricted

  - id: intrinsic.trades.weighted_flow
    category: intrinsic
    description: >
      Predict future trade direction using autocorrelation of recent trades,
      weighted by informativeness (size, age, edge, trader count)
    sub_signals:
      - id: intrinsic.trades.weight.size
        classification: public
      - id: intrinsic.trades.weight.age
        classification: public
      - id: intrinsic.trades.weight.edge
        description: "Buy hitting a strong ask is more informative"
        classification: restricted
      - id: intrinsic.trades.weight.distinct_traders
        description: "Cluster trades within 1ms, count distinct actors"
        classification: restricted
    classification: restricted

  - id: intrinsic.trades.execution_algo_detection
    category: intrinsic
    description: "Detect TWAP/VWAP algos from trade patterns to front-run or fade"
    classification: restricted

  - id: extrinsic.spread.cash_futures
    category: extrinsic
    description: "Spread between Nikkei futures and underlying cash index"
    classification: public

  - id: extrinsic.spread.etf
    category: extrinsic
    description: "Spread against 1570.T and 1357.T Nikkei ETFs"
    classification: public

  - id: regime.volatility
    classification: public
  - id: regime.spread_width
    classification: public
  - id: regime.depth
    classification: public
  - id: regime.volume
    classification: public
  - id: regime.update_rate
    classification: public
  - id: regime.range_position
    classification: internal
  - id: regime.trend
    classification: public

implicit_assumptions:
  - "Trades within 1ms are from the same entity or correlated entities"
  - "Order book pressure is linearly predictive of price"
  - "Market-maker behavior can be identified from order-level heuristics"
  - "Trade autocorrelation is stationary within a regime"
  - "The additive combination of intrinsic and extrinsic factors is optimal"
  - "Hard rule override duration (5-10ms) is the correct horizon for extreme events"
  - "Regime factors are used for manual threshold adjustment only"

unexplored_extensions:
  - "Automatic regime-conditional model parameter adjustment (not manual)"
  - "Non-linear signal combination (multiplicative, neural network)"
  - "Order age × size interaction weighting (currently independent)"
  - "Queue position informativeness (not just quantity)"
  - "Cancel/modify ratio as an additional MM classification feature"
  - "Time-of-day conditioning on signal weights"
  - "Volatility-normalized signal magnitudes"
  - "Cross-signal interaction terms (e.g., weighted pressure × trade flow)"
  - "Adversarial robustness: signal performance when competitors use similar signals"
  - "Extrinsic signal from options markets (implied vol surface changes)"
```

---

## 8. Pipeline Orchestrator

### orchestrator/pipeline.py — Skeleton

```python
"""
Research pipeline for HFT signal discovery.
Claude Code: implement fully with state management, checkpointing, and classification enforcement.
"""
import asyncio
import yaml
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

class HFTResearchPipeline:
    def __init__(self, project_name: str, config_path: str = "config/settings.yaml"):
        with open(config_path) as f:
            self.config = yaml.safe_load(f)
        self.project_dir = Path("projects") / project_name
        self.project_dir.mkdir(parents=True, exist_ok=True)
        self.agents = self._init_agents()

    def _init_agents(self) -> dict:
        """Load system prompts and create agent instances."""
        # Claude Code: implement — load prompts from prompts/system/,
        # match model and temperature from config, instantiate agents
        ...

    async def ingest_model(self, model_path: str):
        """
        Stage 0: Ingest a model description and decompose it.
        This is the entry point for feeding existing models into the lab.
        """
        console.print(Panel("Stage 0: Model Ingestion & Decomposition", style="bold blue"))

        model_text = Path(model_path).read_text()

        # Load signal taxonomy for context
        taxonomy = Path("knowledge_base/taxonomy/signal_taxonomy.yaml").read_text()

        decomposition = await self.agents["decomposition"].run(
            input_data=model_text,
            context=f"Signal taxonomy:\n{taxonomy}"
        )

        # Save decomposition
        output_path = self.project_dir / "decomposition.yaml"
        output_path.write_text(decomposition.content)

        # Enforce classification tagging
        self._enforce_classification(decomposition.content)

        # Human checkpoint
        console.print("[bold yellow]HUMAN CHECKPOINT: Validate decomposition[/bold yellow]")
        input("Press Enter to continue...")

        return decomposition.content

    async def generate_hypotheses(self, decomposition: str):
        """
        Stage 1: Generate research hypotheses from decomposed model.
        """
        console.print(Panel("Stage 1: Hypothesis Generation", style="bold blue"))

        # Gather literature context
        lit_context = await self.agents["literature"].run(
            input_data=decomposition
        )

        hypotheses = await self.agents["hypothesis"].run(
            input_data=decomposition,
            context=f"Literature:\n{lit_context.content}"
        )

        # Display hypothesis rankings
        self._display_hypothesis_table(hypotheses.content)

        # Human selects which to pursue
        console.print("[bold yellow]HUMAN CHECKPOINT: Select hypotheses to pursue[/bold yellow]")
        selected = input("Enter hypothesis IDs (comma-separated): ")

        return hypotheses.content, selected.split(",")

    async def specify_signal(self, hypothesis: str):
        """Stage 2: Formal signal specification."""
        console.print(Panel("Stage 2: Signal Specification", style="bold blue"))

        spec = await self.agents["specification"].run(input_data=hypothesis)

        # Human checkpoint
        console.print("[bold yellow]HUMAN CHECKPOINT: Validate specification[/bold yellow]")
        input("Press Enter to continue...")

        return spec.content

    async def simulate_and_test(self, specification: str):
        """Stage 3: Build simulation, run backtest, statistical evaluation."""
        console.print(Panel("Stage 3: Simulation & Testing", style="bold blue"))

        # Generate simulation code
        sim_code = await self.agents["simulation"].run(input_data=specification)

        # Save and execute simulation code
        code_dir = self.project_dir / "code"
        code_dir.mkdir(exist_ok=True)
        (code_dir / "signal_sim.py").write_text(sim_code.content)

        # Statistical evaluation
        stats = await self.agents["statistics"].run(
            input_data=f"Specification:\n{specification}\n\nSimulation code:\n{sim_code.content}"
        )

        # Adversarial review
        adversarial = await self.agents["adversarial"].run(
            input_data=f"Specification:\n{specification}\n\nResults:\n{stats.content}"
        )

        # Human checkpoint
        console.print("[bold yellow]HUMAN CHECKPOINT: Review backtest results[/bold yellow]")
        input("Press Enter to continue...")

        return sim_code.content, stats.content, adversarial.content

    async def write_research_note(self, hypothesis, spec, stats, adversarial):
        """Stage 4: Produce classified internal research note."""
        console.print(Panel("Stage 4: Research Note", style="bold blue"))

        note = await self.agents["writeup"].run(
            input_data=f"""
            Hypothesis: {hypothesis}
            Specification: {spec}
            Statistical results: {stats}
            Adversarial review: {adversarial}
            """
        )

        # Enforce classification
        self._enforce_classification(note.content)

        # Save
        notes_dir = self.project_dir / "notes"
        notes_dir.mkdir(exist_ok=True)
        (notes_dir / "research_note.md").write_text(note.content)

        return note.content

    async def run_full(self, model_path: str):
        """Execute the full pipeline from model ingestion to research note."""
        decomposition = await self.ingest_model(model_path)
        hypotheses, selected = await self.generate_hypotheses(decomposition)

        for hyp_id in selected:
            hyp_id = hyp_id.strip()
            console.print(Panel(f"Researching hypothesis: {hyp_id}", style="bold green"))

            spec = await self.specify_signal(hyp_id)
            sim, stats, adversarial = await self.simulate_and_test(spec)
            note = await self.write_research_note(hyp_id, spec, stats, adversarial)

        console.print(Panel("Pipeline complete!", style="bold green"))

    def _enforce_classification(self, content: str):
        """Verify that all output sections are tagged with classification levels."""
        # Claude Code: implement — scan for classification tags,
        # reject output if restricted content is untagged
        ...

    def _display_hypothesis_table(self, hypotheses_yaml: str):
        """Pretty-print hypothesis rankings."""
        # Claude Code: implement — parse YAML, display rich Table
        ...
```

---

## 9. Model Intake Script

### scripts/ingest_model.py

```python
"""
Ingest a new model into the research lab.
Usage: python scripts/ingest_model.py --model-file vault/models/xfade.md --name xfade
"""
import asyncio
import typer
from pathlib import Path
from orchestrator.pipeline import HFTResearchPipeline

app = typer.Typer()

@app.command()
def ingest(
    model_file: str = typer.Argument(..., help="Path to model description markdown"),
    name: str = typer.Option(..., help="Short name for the model"),
):
    # Copy model to vault
    vault_path = Path("vault/models") / f"{name}.md"
    vault_path.parent.mkdir(parents=True, exist_ok=True)
    vault_path.write_text(Path(model_file).read_text())

    # Run decomposition
    pipeline = HFTResearchPipeline(project_name=f"ingest_{name}")
    asyncio.run(pipeline.ingest_model(str(vault_path)))

    typer.echo(f"Model '{name}' ingested. Decomposition saved.")

if __name__ == "__main__":
    app()
```

---

## 10. Instructions for Claude Code

When you receive this file, execute the following:

### Phase 1: Core Infrastructure (do first)
1. **Scaffold the entire directory structure** from Section 2
2. **Create all config files** (settings.yaml, security.yaml, instruments.yaml, exchange_specs.yaml)
3. **Write the signal taxonomy** (signal_taxonomy.yaml, regime_taxonomy.yaml, exchange_taxonomy.yaml)
4. **Write all system prompts** from Section 6 into `prompts/system/`
5. **Implement `base_agent.py`** with async retry, rate limiting, structured logging, and classification tag enforcement
6. **Implement all 8 agents** (decomposition, literature, hypothesis, specification, simulation, statistics, writeup, adversarial)
7. **Implement the pipeline orchestrator** with state checkpointing, human review CLI, and classification enforcement

### Phase 2: Simulation Engine (do second)
8. **Build the LOB simulator** (`simulations/orderbook/lob_engine.py`) — support both replay and synthetic generation
9. **Implement core signal library** (`simulations/signals/`) — pressure, hidden liquidity, trade prediction, regime detection
10. **Build the tick-level backtester** with realistic latency and cost models
11. **Build the statistical testing suite** with overfit detection

### Phase 3: Knowledge & Tooling (do third)
12. **Set up ChromaDB knowledge base** with embedding pipeline
13. **Write CLI scripts** (ingest_model.py, new_project.py, run_pipeline.py, signal_explorer.py)
14. **Write comprehensive tests** for agents, simulations, and backtester

### Phase 4: First Run (do last)
15. **Copy the XFade document into `vault/models/xfade.md`**
16. **Run the decomposition agent on it** as a test case — compare output against the reference decomposition in Section 7
17. **Initialize the first research project** from one of the XFade extensions (suggestion: "automatic regime-conditional parameter adjustment")
18. **Create README.md** with setup instructions, architecture diagram, and usage examples

### Key architectural decisions:
- **asyncio everywhere** — agents run concurrently where stages are independent
- **Pydantic models** for all data schemas (signals, hypotheses, specs, results)
- **Classification enforcement** — every output must carry a classification tag; the pipeline should reject untagged restricted content
- **Vault encryption** — use `cryptography.fernet` for at-rest encryption of vault contents
- **Rich CLI** — all output via `rich` (tables, panels, progress bars)
- **Numba-compiled hot paths** — all signal computation and LOB simulation inner loops use `@numba.njit`
- **Polars over Pandas** for tick data — 10-100x faster for columnar operations on large datasets
- **Git-ignore**: `vault/`, `data/raw/`, `.env`, `knowledge_base/embeddings/`
