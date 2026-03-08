# CLAUDE.md — HFT Research Lab

Instructions for Claude Code working on this codebase.

## Project overview

Agentic research lab for HFT signal discovery. Uses the Anthropic SDK to run a multi-agent pipeline that decomposes trading models into atomic signals, generates hypotheses, and produces classified research artifacts.

## Key architectural rules

- **asyncio everywhere**: all agent calls are async; use `asyncio.gather` for independent concurrent calls
- **Pydantic for all schemas**: signals, hypotheses, specs, pipeline state — use Pydantic models, not plain dicts
- **Classification enforcement**: every output must carry a `[CLASSIFICATION: public|internal|restricted]` tag; `ClassificationEnforcer.enforce()` raises on violations in strict mode
- **Numba for hot paths** (Phase 2+): all signal computation and LOB simulation inner loops must use `@numba.njit` — no pure Python loops over tick data
- **Polars over Pandas** for tick data — faster for large columnar datasets
- **Rich for all CLI output**: use `rich` panels, tables, progress spinners — never raw `print()`

## Project structure

```
agents/          Claude-powered agents — one file per agent
orchestrator/    Pipeline, state, classification enforcement, human review
config/          YAML config — edit here to change models/temperatures
prompts/system/  Agent system prompts — edit here to change agent behavior
prompts/templates/  Output document templates
knowledge_base/  Signal/regime/exchange taxonomies + literature index
vault/           PROPRIETARY — git-ignored. Never commit contents.
simulations/     LOB engine, signal library, backtester (Phase 2)
projects/        Auto-generated per research project
scripts/         CLI entry points
tests/           pytest tests
```

## Adding a new agent

1. Add a system prompt to `prompts/system/<name>.md`
2. Create `agents/<name>_agent.py` inheriting `BaseAgent`:
   ```python
   from .base_agent import BaseAgent
   class MyAgent(BaseAgent):
       def __init__(self, model: str, temperature: float = 0.3, max_tokens: int = 8192):
           super().__init__("prompts/system/my_agent.md", model, temperature, max_tokens)
   ```
3. Export from `agents/__init__.py`
4. Add to `_init_agents()` in `orchestrator/pipeline.py`
5. Add temperature entry in `config/settings.yaml`

## Modifying agent behavior

Edit the system prompt in `prompts/system/`. Do not put behavior logic in the Python agent class — keep agents thin wrappers around `BaseAgent`.

## Running the pipeline

```bash
# Full pipeline from model ingestion to research note
python scripts/run_pipeline.py vault/models/xfade.md --project xfade_v1

# Single stage: ingest + decompose only
python scripts/ingest_model.py vault/models/xfade.md --name xfade
```

Pipeline state is checkpointed to `projects/<name>/state.json` after every stage — safe to interrupt and resume.

## Classification rules

- Tag every agent output with `[CLASSIFICATION: level]`
- Never move `restricted` content outside the `vault/` directory
- Never log restricted content to plaintext log files
- `orchestrator/classification.py` has the authoritative keyword list for restricted content detection

## Vault

`vault/` is git-ignored. It holds encrypted model descriptions, signal registry, and research findings. Never commit anything from `vault/` to git. Encryption uses Fernet with a key derived from `VAULT_KEY` in `.env`.

## Testing

```bash
pytest tests/                    # all tests
pytest tests/test_agents.py -v   # agent/classification tests
```

When adding new agents or orchestrator features, add corresponding tests to `tests/test_agents.py`.

## Phase 2 work (simulation engine)

When starting Phase 2, create these files:
- `simulations/orderbook/lob_engine.py` — full LOB with ITCH/MDP3 replay + synthetic generation
- `simulations/signals/pressure.py` — order book pressure signals
- `simulations/signals/hidden_liquidity.py` — iceberg detection
- `simulations/signals/trade_prediction.py` — trade autocorrelation
- `simulations/signals/regime_detection.py` — regime classification
- `simulations/backtester/tick_backtester.py` — tick-level backtester
- `simulations/backtester/cost_model.py` — spread/impact/fee model
- `simulations/backtester/latency_model.py` — latency simulation

All LOB inner loops must use `@numba.njit`. Use Polars DataFrames for tick data storage and replay.

## Environment

```
ANTHROPIC_API_KEY   Required — Anthropic API key
DATA_DIR            Path to raw tick data (LOBSTER, ITCH, MDP3 format)
VAULT_KEY           Vault encryption key (never commit)
```
