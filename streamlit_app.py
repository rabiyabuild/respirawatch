"""Convenience entrypoint for the Streamlit dashboard demo."""

from __future__ import annotations

import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

try:
    from biopharma_forecast.app import main
except ModuleNotFoundError as exc:
    if exc.name == "streamlit":
        raise SystemExit(
            "Streamlit is not installed. Create `.venv`, run `./.venv/bin/pip install '.[demo]'`, "
            "then `./.venv/bin/streamlit run streamlit_app.py`."
        ) from exc
    raise


if __name__ == "__main__":
    main()
