"""
Interactive signal combination explorer.
Usage: python scripts/signal_explorer.py
"""
import yaml
from pathlib import Path
from rich.console import Console
from rich.table import Table

console = Console()


def load_taxonomy() -> dict:
    """Load the signal taxonomy from the knowledge base."""
    path = Path("knowledge_base/taxonomy/signal_taxonomy.yaml")
    return yaml.safe_load(path.read_text())


def explore():
    """Interactive REPL for browsing the signal taxonomy."""
    taxonomy = load_taxonomy()
    console.print("[bold]HFT Signal Explorer[/bold]")
    console.print("Press Ctrl+C to exit\n")

    while True:
        try:
            query = input("Search signals (or 'list' to show all): ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Exiting.[/dim]")
            break
        if query == "list":
            _list_all(taxonomy)
        else:
            _search(taxonomy, query)


def _list_all(taxonomy: dict, prefix: str = "", node: dict | None = None):
    """Recursively list all signals in the taxonomy tree."""
    if node is None:
        node = taxonomy.get("signal_taxonomy", taxonomy)
    for k, v in node.items():
        if isinstance(v, dict):
            if "classification" in v:
                color = {"public": "green", "internal": "yellow", "restricted": "red"}.get(
                    v["classification"], "white"
                )
                console.print(f"  [{color}]{prefix}{k}[/{color}] ({v['classification']})")
                if "description" in v:
                    console.print(f"    {v['description']}")
            else:
                console.print(f"[bold]{prefix}{k}[/bold]")
                _list_all(taxonomy, prefix=prefix + "  ", node=v)


def _search(taxonomy: dict, query: str):
    """Search taxonomy for signals matching the query string."""
    results: list[tuple[str, str, str]] = []
    _walk(taxonomy.get("signal_taxonomy", taxonomy), "", query, results)
    if not results:
        console.print("[yellow]No signals found.[/yellow]")
    for path, desc, cls in results:
        console.print(f"  [cyan]{path}[/cyan] [{cls}]: {desc}")


def _walk(node: dict, path: str, query: str, results: list):
    """Recursively walk taxonomy tree collecting matches."""
    for k, v in node.items():
        full = f"{path}.{k}" if path else k
        if isinstance(v, dict):
            if "classification" in v and query in full.lower():
                results.append((full, v.get("description", ""), v["classification"]))
            else:
                _walk(v, full, query, results)


if __name__ == "__main__":
    explore()
