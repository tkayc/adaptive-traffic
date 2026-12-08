"""Command line entry for the scaffold. No detection or signal logic."""

from __future__ import annotations

from pathlib import Path

import typer

from traffic.utils.config import load_config, load_default_config
from traffic.utils.logging import configure_logging, get_logger

app = typer.Typer(
    add_completion=False,
    help="Adaptive traffic signal scaffold. Detection and control are later phases.",
)


@app.callback(invoke_without_command=True)
def main(
    config: Path | None = typer.Option(
        None,
        "--config",
        exists=False,
        dir_okay=False,
        help="YAML config file. Defaults to configs/default.yaml.",
    ),
) -> None:
    """Load config, configure logging, and print the resolved settings."""
    settings = load_default_config() if config is None else load_config(config)
    configure_logging(settings.logging)
    get_logger("traffic.cli").info("Loaded config for %s", settings.intersection.id)
    typer.echo(settings.model_dump_json(indent=2))
