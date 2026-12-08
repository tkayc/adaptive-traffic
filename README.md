# adaptive-traffic

AI adaptive traffic signal system for urban intersections in Harare, Zimbabwe.

This repository is the project scaffold. Perception, measurement, the decision engine, simulation, live mode, and the controller interface are not implemented yet. They will be added one phase at a time.

Safety-critical signal logic belongs in the controller interface, not in the perception model or the decision layer.

## Phases

1. **Perception** — detect and track vehicles from intersection video
2. **Measurement** — per-approach counts, queue length, and wait time
3. **Decision engine** — allocate green time based on demand
4. **Simulation** — compare adaptive vs fixed timing in SUMO
5. **Live/shadow mode** — run on an edge device
6. **Controller interface** — drive the signal with a strict safety fallback

## Requirements

- Python 3.11

The first install is large: `ultralytics` pulls in PyTorch. The scaffold itself only needs `pydantic`, `pyyaml`, `pytest`, and `typer` to load config and run tests.

## Setup

From the repository root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` instead.

## Tests

```powershell
python -m pytest
```

## Configuration

Settings live in [`configs/default.yaml`](configs/default.yaml) and load into frozen pydantic models in `traffic.utils.config`. Files in `configs/` are resolved from the project root, so `data` becomes an absolute `data/` path. Unknown YAML keys are rejected.

Logging uses the standard library. Call `configure_logging` once at startup with the `logging` section of the config.

Print the resolved config:

```powershell
python scripts/show_config.py
python scripts/show_config.py --config configs/default.yaml
```

After installation, the same command is available as `adaptive-traffic`.

Add new settings by extending both the pydantic model and the YAML file. Keep paths and numeric parameters in config rather than in code.

## Layout

```
src/traffic/
  perception/     video detection and tracking
  measurement/    counts, queues, wait time
  control/        green-time decisions
  sim/            SUMO comparison
  io/             video input and controller output
  utils/          config and logging
configs/          YAML settings
tests/            pytest
scripts/          command-line helpers
data/             local input (gitignored)
outputs/          generated artifacts (gitignored)
models/           weight files (gitignored)
```

`perception`, `control`, and `sim` stay decoupled: they talk through explicit interfaces and do not import each other's internals.
