import json

import numpy as np
import pandas as pd
import pytest

from healthdesert.pipeline.export import Manifest, publish_run

MUNIS = pd.DataFrame(
    {
        "psgc_code": ["0102801000"],
        "name": ["Adams"],
        "latitude": [18.45],
        "longitude": [120.9],
        "population": [2189],
        "vulnerability_weight": [1.2],
    }
)


def test_publish_run(tmp_path):
    scores = pd.DataFrame(
        {"need_score": [81.4], "supply_score": [np.nan]},
        index=pd.Index(["0102801000"], name="psgc_code"),
    )
    m = Manifest("run_001", "mismatch_v0.1", "features_2026_12", "baseline_2026_12", ["nhfr_2026_11"])
    run = publish_run(tmp_path, m, scores, MUNIS)

    assert (tmp_path / "CURRENT").read_text() == "run_001"
    manifest = json.loads((run / "manifest.json").read_text())
    assert manifest["model_version"] == "mismatch_v0.1" and manifest["git_commit"]
    records = json.loads((run / "municipality_scores.json").read_text())
    assert records == [{"psgc_code": "0102801000", "need_score": 81.4, "supply_score": None}]

    with pytest.raises(FileExistsError):  # runs are immutable
        publish_run(tmp_path, m, scores, MUNIS)
