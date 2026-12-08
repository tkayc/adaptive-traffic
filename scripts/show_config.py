"""Print the resolved application config.

Run from the repository after installing the package:

    python scripts/show_config.py
    python scripts/show_config.py --config configs/default.yaml
"""

from __future__ import annotations

from traffic.cli import app

if __name__ == "__main__":
    app()
