"""
Audit all project outputs for proper classification tagging.
Usage: python scripts/classification_audit.py
"""
import re
from pathlib import Path

from rich.console import Console
from rich.table import Table

console = Console()
PATTERN = re.compile(r"\[CLASSIFICATION:\s*(public|internal|restricted)\]", re.IGNORECASE)


def audit():
    """Scan all project markdown and YAML files for classification tags."""
    table = Table(title="Classification Audit")
    table.add_column("File", style="cyan")
    table.add_column("Status")
    table.add_column("Classification")

    paths = sorted(Path("projects").rglob("*.md")) + sorted(Path("projects").rglob("*.yaml"))

    if not paths:
        console.print("[yellow]No files found under projects/[/yellow]")
        return

    for path in paths:
        content = path.read_text(errors="ignore")
        tags = PATTERN.findall(content)
        if tags:
            highest = max(
                tags,
                key=lambda x: {"restricted": 2, "internal": 1, "public": 0}.get(x.lower(), 0),
            )
            table.add_row(str(path), "[green]TAGGED[/green]", highest)
        else:
            table.add_row(str(path), "[yellow]UNTAGGED[/yellow]", "-")

    console.print(table)


if __name__ == "__main__":
    audit()
