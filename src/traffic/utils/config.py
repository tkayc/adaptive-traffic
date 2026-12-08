"""Typed application configuration loaded from YAML."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

PROJECT_MARKER = Path("pyproject.toml")
CONFIG_DIR_NAME = "configs"
DEFAULT_CONFIG_RELATIVE = Path(CONFIG_DIR_NAME) / "default.yaml"


class LoggingSettings(BaseModel):
    """Standard-library logging settings."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    level: LogLevel = "INFO"
    format: str = Field(
        default="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        min_length=1,
    )


class PathSettings(BaseModel):
    """Project directories. Relative values resolve from the project root."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    data_dir: Path = Path("data")
    outputs_dir: Path = Path("outputs")
    models_dir: Path = Path("models")

    def resolved(self, project_root: Path) -> PathSettings:
        return PathSettings(
            data_dir=_resolve_against(project_root, self.data_dir),
            outputs_dir=_resolve_against(project_root, self.outputs_dir),
            models_dir=_resolve_against(project_root, self.models_dir),
        )


class ApproachSettings(BaseModel):
    """One inbound approach. Geometry and signal hardware are added later."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1)
    name: str = Field(min_length=1)


class IntersectionSettings(BaseModel):
    """Site identity. Demand and timing fields are added in later phases."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    city: str = Field(min_length=1)
    country: str = Field(min_length=1)
    approaches: list[ApproachSettings] = Field(default_factory=list)


class AppConfig(BaseModel):
    """Top-level config. Phase-specific sections are added as those phases land."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    project_name: str = Field(min_length=1)
    logging: LoggingSettings = Field(default_factory=LoggingSettings)
    paths: PathSettings = Field(default_factory=PathSettings)
    intersection: IntersectionSettings

    def with_resolved_paths(self, project_root: Path) -> AppConfig:
        return self.model_copy(update={"paths": self.paths.resolved(project_root)})


def _resolve_against(project_root: Path, path: Path) -> Path:
    if path.is_absolute():
        return path
    return (project_root / path).resolve()


def project_root_for(config_path: Path) -> Path:
    """Return the project root for a config file that lives in ``configs/``."""
    resolved = config_path.resolve()
    if resolved.parent.name == CONFIG_DIR_NAME:
        return resolved.parent.parent
    return resolved.parent


def default_config_path(start: Path | None = None) -> Path:
    """Find ``configs/default.yaml`` by walking upward for ``pyproject.toml``."""
    current = (start or Path.cwd()).resolve()
    for directory in (current, *current.parents):
        if (directory / PROJECT_MARKER).is_file():
            return directory / DEFAULT_CONFIG_RELATIVE
    return current / DEFAULT_CONFIG_RELATIVE


def load_config(config_path: str | Path) -> AppConfig:
    """Load and validate a YAML config, resolving relative paths."""
    path = Path(config_path)
    if not path.is_file():
        raise FileNotFoundError(f"Config file not found: {path}")
    loaded: object = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(loaded, Mapping):
        raise ValueError(f"Config file must be a YAML mapping: {path}")
    config = AppConfig.model_validate(dict(loaded))
    return config.with_resolved_paths(project_root_for(path))


def load_default_config(start: Path | None = None) -> AppConfig:
    """Load ``configs/default.yaml`` from the project that contains ``start``."""
    return load_config(default_config_path(start))
