import pandas as pd
import pytest

from api.app.services import runs
from healthdesert.pipeline.export import Manifest, publish_run


@pytest.fixture
def published_run(tmp_path, monkeypatch):
    """A tiny published run with three municipalities, wired into the API."""
    munis = pd.DataFrame(
        {
            "psgc_code": ["0102801000", "0102802000", "0102803000"],
            "name": ["Adams", "Bacarra", "Badoc"],
            "latitude": [18.45, 18.25, 17.93],
            "longitude": [120.90, 120.61, 120.48],
            "population": [2189, 33496, 32678],
            "vulnerability_weight": [1.5, 1.0, 1.2],
        }
    )
    scores = pd.DataFrame(
        {
            "name": munis["name"].to_list(),
            "population": munis["population"].to_list(),
            "need_score": [81.4, 40.0, 60.0],
            "supply_score": [20.0, 70.0, None],
            "mismatch_score": [80.7, 35.0, None],
            "mismatch_class": ["Critical mismatch", "No marked mismatch", None],
            "data_quality_score": [91.0, 88.0, 40.0],
            "confidence_score": [80.0, 85.0, 30.0],
        },
        index=pd.Index(munis["psgc_code"], name="psgc_code"),
    )
    manifest = Manifest("test_run", "mismatch_v0.1", "f1", "d1", ["nhfr_2026_11"], git_commit="abc123")
    publish_run(tmp_path, manifest, scores, munis)
    monkeypatch.setenv("RUNS_DIR", str(tmp_path))
    runs._load.cache_clear()
    yield tmp_path
    runs._load.cache_clear()
