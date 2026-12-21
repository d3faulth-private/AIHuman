"""AIHuman command-line interface."""
from pathlib import Path
from typing import Annotated

import typer
import yaml
from rich.console import Console
from rich.table import Table

from aihuman import __version__
from aihuman.core.scanner import scan_path
from aihuman.reporting.json_report import write_json

app = typer.Typer(
    name="aihuman",
    help="AI-assisted application security testing. Initial mode is local and read-only.",
    no_args_is_help=True,
)
console = Console()


def version_callback(value: bool) -> None:
    if value:
        console.print(f"AIHuman {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[bool | None, typer.Option("--version", callback=version_callback, is_eager=True)] = None,
) -> None:
    """AIHuman security testing framework."""


@app.command()
def init(
    directory: Annotated[Path, typer.Option("--directory", "-d")] = Path("."),
) -> None:
    """Create a starter AIHuman configuration."""
    config_dir = directory / ".aihuman"
    config_path = config_dir / "config.yaml"
    if config_path.exists():
        raise typer.BadParameter(f"Configuration already exists: {config_path}")
    config_dir.mkdir(parents=True, exist_ok=True)
    config_path.write_text(
        "version: 1\n"
        "scan:\n"
        "  max_file_size_kb: 1024\n"
        "  exclude_dirs: [.git, .venv, venv, node_modules, dist, build]\n"
        "providers:\n"
        "  default: null\n"
        "  openai: {enabled: false, model: null, api_key_env: OPENAI_API_KEY}\n"
        "  anthropic: {enabled: false, model: null, api_key_env: ANTHROPIC_API_KEY}\n"
        "  openrouter: {enabled: false, model: null, api_key_env: OPENROUTER_API_KEY}\n"
        "  ollama: {enabled: false, model: null, base_url: http://127.0.0.1:11434}\n",
        encoding="utf-8",
    )
    console.print(f"[green]Created[/green] {config_path}")


@app.command()
def scan(
    target: Annotated[Path, typer.Argument(exists=True, file_okay=True, dir_okay=True, readable=True)],
    output_format: Annotated[str, typer.Option("--format", case_sensitive=False)] = "table",
    output: Annotated[Path | None, typer.Option("--output", "-o")] = None,
    config: Annotated[Path | None, typer.Option("--config")] = None,
) -> None:
    """Run safe, read-only checks against a local source file or directory."""
    if output_format not in {"table", "json"}:
        raise typer.BadParameter("Format must be 'table' or 'json'.")
    if config is not None:
        try:
            loaded = yaml.safe_load(config.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError) as exc:
            raise typer.BadParameter(f"Could not read config: {exc}") from exc
        if not isinstance(loaded, dict):
            raise typer.BadParameter("Config root must be a YAML mapping.")
    findings = scan_path(target)
    if output_format == "json":
        destination = output or Path("aihuman-report.json")
        write_json(findings, destination, target)
        console.print(f"[green]JSON report written:[/green] {destination}")
    elif output:
        raise typer.BadParameter("--output is supported with --format json.")
    if output_format == "table":
        table = Table(title=f"AIHuman findings — {target}")
        table.add_column("Severity")
        table.add_column("Rule")
        table.add_column("Location")
        table.add_column("Finding")
        for finding in findings:
            table.add_row(
                finding.severity.upper(), finding.rule_id,
                f"{finding.path}:{finding.line}", finding.title,
            )
        console.print(table)
        console.print(f"{len(findings)} candidate finding(s). Static matches require manual validation.")


if __name__ == "__main__":
    app()
