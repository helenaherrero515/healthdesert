import pandas as pd
import pytest

from healthdesert.ingestion.provenance import (
    REGISTRY_COLUMNS,
    RegistryError,
    check_versioned_filename,
    get_source,
    load_registry,
    sha256,
    validate_registry,
)


def _registry(**overrides):
    row = {c: "" for c in REGISTRY_COLUMNS}
    row.update(
        source_id="nhfr_2026_11",
        agency="DOH",
        dataset_name="National Health Facility Registry",
        dataset_version="2026-11",
        download_date="2026-12-01",
        release_date="2026-11-15",
    )
    row.update(overrides)
    return pd.DataFrame([row])


def test_committed_registry_loads():
    df = load_registry("data/metadata/data_sources.csv")
    assert list(df.columns) == REGISTRY_COLUMNS


def test_valid_registry_and_lookup():
    df = _registry()
    assert validate_registry(df) == []
    assert get_source(df, "nhfr_2026_11").agency == "DOH"
    with pytest.raises(RegistryError):
        get_source(df, "unknown")


def test_registry_flags_bad_dates_and_empty_fields():
    problems = validate_registry(_registry(download_date="01/12/2026", agency=""))
    assert "download_date must be YYYY-MM-DD" in problems
    assert "empty agency" in problems


@pytest.mark.parametrize("name", ["nhfr_2026_11.csv", "psgc_2026_q3.xlsx", "fies_2023_v3.parquet"])
def test_versioned_names_accepted(name):
    check_versioned_filename(name)


@pytest.mark.parametrize("name", ["latest.csv", "facilities.csv", "final.xlsx", "NHFR latest.csv"])
def test_unversioned_names_rejected(name):
    with pytest.raises(RegistryError):
        check_versioned_filename(name)


def test_sha256(tmp_path):
    p = tmp_path / "a.txt"
    p.write_bytes(b"abc")
    assert sha256(p).startswith("ba7816bf")
