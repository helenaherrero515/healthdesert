from fastapi.testclient import TestClient

from api.app.main import app

client = TestClient(app)


def test_simulate_facility(published_run):
    r = client.post(
        "/api/v1/simulate/facility",
        json={"count": 1, "travel_threshold_minutes": 30, "objective": "population"},
    )
    assert r.status_code == 200
    body = r.json()
    assert len(body["recommended_psgc"]) == 1
    assert body["population_newly_covered"] > 0
    assert any("simulated potential" in a for a in body["assumptions"])


def test_simulate_facility_covers_everyone_with_enough_sites(published_run):
    body = client.post(
        "/api/v1/simulate/facility", json={"count": 3, "travel_threshold_minutes": 5}
    ).json()
    assert body["population_newly_covered"] == 2189 + 33496 + 32678


def test_simulate_facility_validates_input(published_run):
    r = client.post("/api/v1/simulate/facility", json={"count": 0})
    assert r.status_code == 422
