"""
Research pipeline for HFT signal discovery.
"""
import asyncio
from pathlib import Path

import yaml
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

from agents import (
    AdversarialAgent,
    DecompositionAgent,
    HypothesisAgent,
    LiteratureAgent,
    SimulationAgent,
    SpecificationAgent,
    StatisticsAgent,
    WriteupAgent,
)
from orchestrator.classification import ClassificationEnforcer, ClassificationError
from orchestrator.human_review import HumanReview
from orchestrator.state import PipelineState

console = Console()


class HFTResearchPipeline:
    """End-to-end HFT signal research pipeline.

    Orchestrates 8 specialized Claude agents through a structured research
    workflow: model ingestion → decomposition → literature mapping →
    hypothesis generation → signal specification → simulation → statistical
    testing → adversarial review → research note.

    Human review checkpoints are inserted at key stages. Pipeline state is
    checkpointed to disk after each stage so the pipeline can be resumed.
    """

    def __init__(self, project_name: str, config_path: str = "config/settings.yaml"):
        """Initialize the pipeline.

        Args:
            project_name: Short identifier for this research project. Used as
                          the subdirectory name under `projects/`.
            config_path: Path to the settings YAML file.
        """
        with open(config_path) as f:
            self.config = yaml.safe_load(f)

        self.project_dir = Path("projects") / project_name
        self.project_dir.mkdir(parents=True, exist_ok=True)

        self.agents = self._init_agents()
        self.enforcer = ClassificationEnforcer()
        self.reviewer = HumanReview()

        state_path = self.project_dir / "state.json"
        if state_path.exists():
            self.state = PipelineState.load(state_path)
            console.print(f"[green]Resumed pipeline state: {self.state.current_stage}[/green]")
        else:
            self.state = PipelineState(project_name=project_name)
            self._save_state()

    def _init_agents(self) -> dict:
        """Instantiate all 8 agents with settings from config.

        Returns:
            Dict mapping agent name to agent instance.
        """
        cfg = self.config["anthropic"]
        deep = cfg["deep_model"]
        fast = cfg["fast_model"]
        temps = cfg["temperature"]
        max_tok = cfg["max_tokens"]

        return {
            "decomposition": DecompositionAgent(deep, temps["decomposition"], max_tok),
            "literature": LiteratureAgent(fast, temps["literature"], max_tok),
            "hypothesis": HypothesisAgent(deep, temps["hypothesis"], max_tok),
            "specification": SpecificationAgent(fast, temps["specification"], max_tok),
            "simulation": SimulationAgent(fast, temps["simulation"], max_tok),
            "statistics": StatisticsAgent(fast, temps["statistics"], max_tok),
            "writeup": WriteupAgent(fast, temps["writeup"], max_tok),
            "adversarial": AdversarialAgent(deep, temps["adversarial"], max_tok),
        }

    async def ingest_model(self, model_path: str) -> str:
        """Stage 0: Read model description and run decomposition agent.

        Reads the model file, loads the signal taxonomy as context, runs the
        decomposition agent, saves the output, enforces classification, and
        pauses for human review.

        Args:
            model_path: Path to the model description file (markdown or text).

        Returns:
            The decomposition agent's output as a string (YAML).
        """
        console.print(Panel("Stage 0: Model Ingestion & Decomposition", style="bold blue"))
        model_text = Path(model_path).read_text()
        taxonomy = Path("knowledge_base/taxonomy/signal_taxonomy.yaml").read_text()

        with Progress(SpinnerColumn(), TextColumn("{task.description}"), console=console) as p:
            task = p.add_task("Running decomposition agent...", total=None)
            decomposition = await self.agents["decomposition"].run(
                input_data=model_text,
                context=f"Signal taxonomy:\n{taxonomy}",
            )
            p.remove_task(task)

        output_path = self.project_dir / "decomposition.yaml"
        output_path.write_text(decomposition.content)

        self._enforce_classification(decomposition.content)
        self.enforcer.audit_log("decomposition", decomposition.classification, decomposition.content)

        self.state.decomposition = decomposition.content
        self.state.model_path = model_path
        self.state.mark_stage_complete("decomposition")
        self._save_state()

        self.reviewer.checkpoint("Validate decomposition", decomposition.content)
        return decomposition.content

    async def generate_hypotheses(self, decomposition: str) -> tuple[str, list[str]]:
        """Stage 1: Run literature agent then hypothesis agent; human selects hypotheses.

        Args:
            decomposition: The decomposition YAML string from Stage 0.

        Returns:
            Tuple of (hypotheses_yaml, selected_hypothesis_ids).
        """
        console.print(Panel("Stage 1: Hypothesis Generation", style="bold blue"))

        with Progress(SpinnerColumn(), TextColumn("{task.description}"), console=console) as p:
            task = p.add_task("Gathering literature context...", total=None)
            lit_context = await self.agents["literature"].run(input_data=decomposition)
            p.update(task, description="Generating hypotheses...")
            hypotheses = await self.agents["hypothesis"].run(
                input_data=decomposition,
                context=f"Literature context:\n{lit_context.content}",
            )
            p.remove_task(task)

        hyp_path = self.project_dir / "hypotheses.yaml"
        hyp_path.write_text(hypotheses.content)

        self.state.hypotheses = hypotheses.content
        self.state.mark_stage_complete("hypotheses")
        self._save_state()

        selected = self.reviewer.select_hypotheses(hypotheses.content)
        self.state.selected_hypothesis_ids = selected
        self._save_state()

        return hypotheses.content, selected

    async def specify_signal(self, hypothesis_id: str, hypotheses_yaml: str) -> str:
        """Stage 2: Generate formal signal specification for a hypothesis.

        Args:
            hypothesis_id: The hypothesis ID to specify (e.g., 'H001').
            hypotheses_yaml: Full hypotheses YAML from Stage 1.

        Returns:
            The signal specification as a markdown string.
        """
        console.print(Panel(f"Stage 2: Signal Specification — {hypothesis_id}", style="bold blue"))

        with Progress(SpinnerColumn(), TextColumn("{task.description}"), console=console) as p:
            task = p.add_task("Generating specification...", total=None)
            spec = await self.agents["specification"].run(
                input_data=f"Hypothesis ID: {hypothesis_id}\n\nAll hypotheses:\n{hypotheses_yaml}"
            )
            p.remove_task(task)

        spec_path = self.project_dir / f"spec_{hypothesis_id}.md"
        spec_path.write_text(spec.content)

        self.state.specifications[hypothesis_id] = spec.content
        self.state.mark_stage_complete(f"spec_{hypothesis_id}")
        self._save_state()

        self.reviewer.checkpoint(f"Validate specification for {hypothesis_id}", spec.content)
        return spec.content

    async def simulate_and_test(
        self, hypothesis_id: str, specification: str
    ) -> tuple[str, str, str]:
        """Stage 3: Generate simulation code; run statistics and adversarial review in parallel.

        Args:
            hypothesis_id: Hypothesis ID string.
            specification: Signal specification markdown from Stage 2.

        Returns:
            Tuple of (simulation_code, statistics_yaml, adversarial_markdown).
        """
        console.print(Panel(f"Stage 3: Simulation & Testing — {hypothesis_id}", style="bold blue"))

        with Progress(SpinnerColumn(), TextColumn("{task.description}"), console=console) as p:
            task = p.add_task("Generating simulation code...", total=None)
            sim_code = await self.agents["simulation"].run(input_data=specification)

            code_dir = self.project_dir / "code"
            code_dir.mkdir(exist_ok=True)
            (code_dir / f"signal_sim_{hypothesis_id}.py").write_text(sim_code.content)

            p.update(task, description="Running statistics & adversarial review (parallel)...")
            stats_task = self.agents["statistics"].run(
                input_data=f"Specification:\n{specification}\n\nSimulation:\n{sim_code.content}"
            )
            adv_task = self.agents["adversarial"].run(
                input_data=f"Specification:\n{specification}"
            )
            stats, adversarial = await asyncio.gather(stats_task, adv_task)
            p.remove_task(task)

        results_dir = self.project_dir / "results"
        results_dir.mkdir(exist_ok=True)
        (results_dir / f"stats_{hypothesis_id}.yaml").write_text(stats.content)
        (results_dir / f"adversarial_{hypothesis_id}.md").write_text(adversarial.content)

        self.state.simulations[hypothesis_id] = sim_code.content
        self.state.statistics[hypothesis_id] = stats.content
        self.state.adversarial_reviews[hypothesis_id] = adversarial.content
        self.state.mark_stage_complete(f"sim_{hypothesis_id}")
        self._save_state()

        self.reviewer.checkpoint(
            f"Review backtest results for {hypothesis_id}",
            f"STATS:\n{stats.content[:1000]}\n\nADVERSARIAL:\n{adversarial.content[:1000]}",
        )
        return sim_code.content, stats.content, adversarial.content

    async def write_research_note(
        self,
        hypothesis_id: str,
        hypothesis: str,
        spec: str,
        stats: str,
        adversarial: str,
    ) -> str:
        """Stage 4: Synthesize all results into a classified research note.

        Args:
            hypothesis_id: Hypothesis ID string.
            hypothesis: Hypothesis description (or full hypotheses YAML context).
            spec: Signal specification markdown.
            stats: Statistical evaluation YAML.
            adversarial: Adversarial review markdown.

        Returns:
            The final tagged research note as a markdown string.
        """
        console.print(Panel(f"Stage 4: Research Note — {hypothesis_id}", style="bold blue"))

        with Progress(SpinnerColumn(), TextColumn("{task.description}"), console=console) as p:
            task = p.add_task("Writing research note...", total=None)
            note = await self.agents["writeup"].run(
                input_data=(
                    f"Hypothesis ID: {hypothesis_id}\n"
                    f"Hypothesis: {hypothesis}\n\n"
                    f"Specification:\n{spec}\n\n"
                    f"Statistical results:\n{stats}\n\n"
                    f"Adversarial review:\n{adversarial}"
                )
            )
            p.remove_task(task)

        self._enforce_classification(note.content)
        self.enforcer.audit_log("writeup", note.classification, note.content)
        tagged = self.enforcer.tag_document(note.content, note.classification)

        notes_dir = self.project_dir / "notes"
        notes_dir.mkdir(exist_ok=True)
        (notes_dir / f"research_note_{hypothesis_id}.md").write_text(tagged)

        self.state.research_notes[hypothesis_id] = tagged
        self.state.mark_stage_complete(f"note_{hypothesis_id}")
        self._save_state()

        return tagged

    async def run_full(self, model_path: str) -> None:
        """Execute the full pipeline from model ingestion to research notes.

        Args:
            model_path: Path to the model description file.
        """
        decomposition = await self.ingest_model(model_path)
        hypotheses_yaml, selected_ids = await self.generate_hypotheses(decomposition)

        for hyp_id in selected_ids:
            console.print(Panel(f"Researching: {hyp_id}", style="bold green"))
            spec = await self.specify_signal(hyp_id, hypotheses_yaml)
            sim, stats, adversarial = await self.simulate_and_test(hyp_id, spec)
            await self.write_research_note(hyp_id, hypotheses_yaml, spec, stats, adversarial)

        console.print(Panel("[bold green]Pipeline complete![/bold green]"))

    def _enforce_classification(self, content: str) -> None:
        """Delegate classification enforcement to ClassificationEnforcer.

        Args:
            content: Content to validate.

        Raises:
            ClassificationError: If strict mode is on and untagged restricted
                                 content is detected.
        """
        strict = self.config["pipeline"]["classification_enforcement"] == "strict"
        try:
            self.enforcer.enforce(content, strict=strict)
        except ClassificationError as e:
            console.print(f"[red]CLASSIFICATION ERROR: {e}[/red]")
            raise

    def _save_state(self) -> None:
        """Persist current pipeline state to disk."""
        self.state.save(self.project_dir / "state.json")
