"""Publish a scoring run with reproducibility metadata (plan §106, §137-138).

A run is a directory ``<out>/<run_id>/`` containing:
- ``manifest.json``: model/feature/data versions, git commit, timestamp;
- ``municipality_scores.json``: one record per PSGC, consumed by the API;
- ``municipalities.csv``: demand points for the simulators (psgc, lat, lon,
  population, vulnerability_weight).
The API serves the run named in ``<out>/CURRENT``.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

SIMULATOR_COLUMNS = ["psgc_code", "name", "latitude", "longitude", "population", "vulnerability_weight"]


def git_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


@dataclass
class Manifest:
    run_id: str
    model_version: str
    feature_version: str
    data_version: str
    data_sources: list[str]
    git_commit: str = field(default_factory=git_commit)
    generated_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat(timespec="seconds"))


def _records(scores: pd.DataFrame) -> list[dict]:
    clean = scores.astype(object).where(scores.notna(), None)
    return clean.reset_index().to_dict(orient="records")


def publish_run(
    out_dir: str | Path,
    manifest: Manifest,
    scores: pd.DataFrame,
    municipalities: pd.DataFrame,
    make_current: bool = True,
) -> Path:
    """Write a run directory. ``scores`` is indexed by psgc_code."""
    missing = set(SIMULATOR_COLUMNS) - set(municipalities.columns)
    if missing:
        raise ValueError(f"municipalities missing columns: {sorted(missing)}")
    if scores.index.name != "psgc_code" or scores.index.duplicated().any():
        raise ValueError("scores must be uniquely indexed by psgc_code")

    run = Path(out_dir) / manifest.run_id
    run.mkdir(parents=True, exist_ok=False)  # runs are immutable
    (run / "manifest.json").write_text(json.dumps(asdict(manifest), indent=2))
    (run / "municipality_scores.json").write_text(json.dumps(_records(scores), indent=1))
    municipalities[SIMULATOR_COLUMNS].to_csv(run / "municipalities.csv", index=False)
    if make_current:
        (Path(out_dir) / "CURRENT").write_text(manifest.run_id)
    return run
