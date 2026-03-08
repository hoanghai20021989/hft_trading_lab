# HFT Research Lab — Agentic Model Discovery Engine

An agentic research lab that ingests proprietary trading models, decomposes them into atomic signal primitives, identifies unexplored extensions, and produces implementable research artifacts.

## What it does

```
Existing Model (e.g. XFade)
  → Decompose into atomic signal components
  → Classify each component (novel vs. known, exploited vs. unexplored)
  → Cross-pollinate components across models
  → Generate research hypotheses
  → Specify, simulate, and backtest
  → Produce internal research notes (classified)
```

## Setup

```bash
# Install dependencies
pip install -e .

# Configure environment
cp .env.example .env
# Edit .env: add ANTHROPIC_API_KEY and DATA_DIR

# Verify
python -c "from agents import DecompositionAgent; print('OK')"
```

## Architecture

```
hft_trading_lab/
├── agents/                 # Claude-powered research agents (8 total)
│   ├── base_agent.py       # Async base: retry, rate limiting, classification enforcement
│   ├── decomposition_agent.py
│   ├── literature_agent.py
│   ├── hypothesis_agent.py
│   ├── specification_agent.py
│   ├── simulation_agent.py
│   ├── statistics_agent.py
│   ├── writeup_agent.py
│   └── adversarial_agent.py
├── orchestrator/           # Pipeline coordination
│   ├── pipeline.py         # End-to-end research pipeline with checkpointing
│   ├── state.py            # JSON-serialized pipeline state
│   ├── human_review.py     # Human-in-the-loop CLI checkpoints
│   └── classification.py   # Classification tag enforcement
├── config/                 # YAML configuration
├── prompts/                # System prompts and output templates
├── knowledge_base/         # Signal taxonomy, regime taxonomy, exchange specs
├── vault/                  # PROPRIETARY — git-ignored, encrypted at rest
├── simulations/            # LOB simulator, signal library, backtester [Phase 2]
├── projects/               # One dir per research project
└── scripts/                # CLI entry points
```

## Pipeline stages

| Stage | Agent(s) | Human checkpoint |
|-------|----------|-----------------|
| 0. Ingest model | decomposition | Validate signal extraction |
| 1. Generate hypotheses | literature + hypothesis | Select which to pursue |
| 2. Specify signal | specification | Validate before code |
| 3. Simulate & test | simulation + statistics + adversarial | Review results |
| 4. Write research note | writeup | — |

Statistics and adversarial agents run concurrently in Stage 3.

## Usage

### Ingest a model and run the full pipeline

```bash
python scripts/run_pipeline.py vault/models/xfade.md --project xfade_v1
```

### Ingest only (decomposition + human review)

```bash
python scripts/ingest_model.py vault/models/xfade.md --name xfade
```

### Start a new research project manually

```bash
python scripts/new_project.py my_project --hypothesis-id H003
```

### Explore the signal taxonomy interactively

```bash
python scripts/signal_explorer.py
```

### Audit classification tags across all outputs

```bash
python scripts/classification_audit.py
```

## Classification system

All outputs carry one of three classification levels:

| Level | Meaning |
|-------|---------|
| `public` | Known in literature, safe to share |
| `internal` | Internal work, standard NDA |
| `restricted` | Novel IP — no interns, no JIRA, no external discussion |

The pipeline enforces tagging in strict mode. Untagged content containing restricted keywords raises `ClassificationError`.

## Configuration

`config/settings.yaml` controls model selection and temperatures:

- **Deep model** (`claude-opus-4`): decomposition, hypothesis, adversarial
- **Fast model** (`claude-sonnet-4`): specification, simulation, statistics, writeup

## Phases

- **Phase 1** (complete): Core infrastructure — agents, orchestrator, config, taxonomies, prompts
- **Phase 2** (next): Simulation engine — LOB simulator, signal library, tick backtester
- **Phase 3**: Knowledge base — ChromaDB embeddings, literature indexing
- **Phase 4**: First run — XFade decomposition, first research project

## Tests

```bash
pytest tests/
```
