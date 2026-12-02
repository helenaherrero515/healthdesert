from fastapi.testclient import TestClient

from api.app.main import app

client = TestClient(app)


def test_municipality_scores(published_run):
    r = client.get("/api/v1/municipalities/0102801000/scores")
    assert r.status_code == 200
    body = r.json()
    assert body["scores"]["mismatch_class"] == "Critical mismatch"
    assert body["versions"]["git_commit"] == "abc123"
    assert body["data_quality"]["confidence"] == 80.0


def test_unknown_psgc_is_404(published_run):
    assert client.get("/api/v1/municipalities/9999999999/scores").status_code == 404


def test_map_layer(published_run):
    fc = client.get("/api/v1/map/mismatch").json()
    assert fc["type"] == "FeatureCollection" and len(fc["features"]) == 3
    props = {f["properties"]["psgc"]: f["properties"] for f in fc["features"]}
    assert props["0102801000"]["mismatch"] == 80.7
    assert props["0102803000"]["mismatch"] is None  # unknown stays null


def test_compare(published_run):
    r = client.post("/api/v1/compare", json={"psgc_codes": ["0102801000", "0102802000"]})
    assert [m["name"] for m in r.json()] == ["Adams", "Bacarra"]


def test_no_run_is_503(tmp_path, monkeypatch):
    monkeypatch.setenv("RUNS_DIR", str(tmp_path))
    assert client.get("/api/v1/map/need").status_code == 503
