import pytest

from api.app.services import runs


def test_current_run(published_run):
    run = runs.current_run()
    assert run.manifest["git_commit"] == "abc123"
    assert run.scores["0102801000"]["mismatch_class"] == "Critical mismatch"
    assert len(run.municipalities) == 3


def test_missing_run(tmp_path, monkeypatch):
    monkeypatch.setenv("RUNS_DIR", str(tmp_path))
    with pytest.raises(runs.RunNotFound):
        runs.current_run()
