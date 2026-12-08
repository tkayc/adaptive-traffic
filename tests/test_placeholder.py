"""Placeholder smoke test for the scaffold."""

from __future__ import annotations

from pathlib import Path

import traffic
import traffic.control
import traffic.io
import traffic.measurement
import traffic.perception
import traffic.sim
import traffic.utils
from traffic.utils.config import load_default_config
from traffic.utils.logging import configure_logging, get_logger


def test_placeholder() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    config = load_default_config(repo_root)

    assert traffic.__version__ == "0.1.0"
    assert traffic.perception.__doc__
    assert traffic.measurement.__doc__
    assert traffic.control.__doc__
    assert traffic.sim.__doc__
    assert traffic.io.__doc__
    assert traffic.utils.__doc__
    assert config.project_name == "adaptive-traffic"
    assert config.intersection.city == "Harare"
    assert config.intersection.country == "Zimbabwe"
    assert config.intersection.approaches == []
    assert config.paths.data_dir == (repo_root / "data").resolve()
    assert config.paths.outputs_dir == (repo_root / "outputs").resolve()
    assert config.paths.models_dir == (repo_root / "models").resolve()

    configure_logging(config.logging)
    assert get_logger("traffic.placeholder").name == "traffic.placeholder"
