"""
Human-in-the-loop review checkpoints for the research pipeline.
"""
import yaml
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


class HumanReview:
    """CLI interface for human review checkpoints."""

    def checkpoint(self, stage: str, content: str, options: list[str] | None = None) -> str:
        """Display content and wait for human input.

        Args:
            stage: Name of the current pipeline stage (displayed in panel header).
            content: The content to display. Truncated to 2000 chars for display.
            options: If provided, present as a numbered list and return the chosen index.
                     If None, simply wait for Enter and return empty string.

        Returns:
            The user's input: selected option index (as string) or empty string.
        """
        console.print(Panel(f"[bold yellow]HUMAN CHECKPOINT: {stage}[/bold yellow]"))
        console.print(content[:2000] + ("..." if len(content) > 2000 else ""))
        if options:
            for i, opt in enumerate(options):
                console.print(f"  [{i}] {opt}")
            return input(f"Select option (0-{len(options) - 1}): ").strip()
        input("\nPress Enter to continue...")
        return ""

    def select_hypotheses(self, hypotheses_yaml: str) -> list[str]:
        """Display hypothesis table and return selected IDs.

        Parses the hypotheses YAML, renders a rich table with key scoring fields,
        and prompts the user to enter comma-separated hypothesis IDs to pursue.

        Args:
            hypotheses_yaml: YAML string produced by the hypothesis agent. Expected
                             to be a list of hypothesis cards or a dict with a
                             'hypotheses' key.

        Returns:
            List of hypothesis ID strings selected by the user.
        """
        try:
            data = yaml.safe_load(hypotheses_yaml)
            hypotheses = data if isinstance(data, list) else data.get("hypotheses", [])
        except Exception:
            console.print("[red]Could not parse hypotheses YAML — entering IDs manually[/red]")
            raw = input("Enter hypothesis IDs to pursue (comma-separated): ")
            return [h.strip() for h in raw.split(",") if h.strip()]

        table = Table(title="Research Hypotheses")
        table.add_column("ID", style="cyan")
        table.add_column("Title")
        table.add_column("Score", justify="right")
        table.add_column("Novelty", justify="right")
        table.add_column("Tractability", justify="right")
        table.add_column("Classification", style="yellow")

        for h in hypotheses:
            table.add_row(
                str(h.get("hypothesis_id", "?")),
                str(h.get("title", ""))[:50],
                str(h.get("composite_score", "?")),
                str(h.get("novelty", "?")),
                str(h.get("tractability", "?")),
                str(h.get("classification", "public")),
            )

        console.print(table)
        raw = input("Enter hypothesis IDs to pursue (comma-separated): ")
        return [h.strip() for h in raw.split(",") if h.strip()]
