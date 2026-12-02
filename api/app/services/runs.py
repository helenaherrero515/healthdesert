"""Read-only access to the current published scoring run.

The analytical pipeline writes runs with ``healthdesert.pipeline.export``; the
API never recomputes scores (plan §133). ``RUNS_DIR`` points at the directory
containing ``CURRENT`` and the run folders.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import pandas as pd


class RunNotFound(RuntimeError):
    pass


@dataclass(frozen=True)
class Run:
    manifest: dict
    scores: dict[str, dict]
    municipalities: pd.DataFrame


def runs_dir() -> Path:
    return Path(os.getenv("RUNS_DIR", "data/processed/runs"))


@lru_cache(maxsize=4)
def _load(run_path: str) -> Run:
    path = Path(run_path)
    manifest = json.loads((path / "manifest.json").read_text())
    records = json.loads((path / "municipality_scores.json").read_text())
    munis = pd.read_csv(path / "municipalities.csv", dtype={"psgc_code": str})
    return Run(manifest, {r["psgc_code"]: r for r in records}, munis)


def current_run() -> Run:
    base = runs_dir()
    pointer = base / "CURRENT"
    if not pointer.exists():
        raise RunNotFound(f"no published run in {base}")
    return _load(str(base / pointer.read_text().strip()))
