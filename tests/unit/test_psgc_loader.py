import pandas as pd
import pytest

from healthdesert.ingestion.psgc_loader import load_psgc, tidy_psgc

RAW = pd.DataFrame(
    {
        "10-digit PSGC": ["0100000000", "0102800000", "102801000", "0102801001", None],
        "Name": [" Region I ", "Ilocos Norte", "Adams", "Adams (Pob.)", "Note: ..."],
        "Geographic Level": ["Reg", "Prov", "Mun", "Bgy", None],
        "2020 Population": ["5301139", "609588", "2189", "2189", None],
    }
)


def test_tidy_psgc():
    df = tidy_psgc(RAW.dropna(subset=["10-digit PSGC"]))
    assert len(df) == 4
    assert df.loc[2, "psgc_code"] == "0102801000"  # zero-padded
    assert df.loc[0, "name"] == "Region I"
    assert df.loc[3, "parent_psgc_code"] == "0102801000"
    assert df.loc[2, "population"] == 2189


def test_tidy_psgc_rejects_unknown_level():
    bad = RAW.dropna(subset=["10-digit PSGC"]).assign(**{"Geographic Level": "Town"})
    with pytest.raises(ValueError, match="unknown geographic levels"):
        tidy_psgc(bad)


def test_tidy_psgc_requires_columns():
    with pytest.raises(ValueError, match="psgc_code"):
        tidy_psgc(pd.DataFrame({"Name": ["x"], "Geographic Level": ["Reg"]}))


def test_load_psgc_csv(tmp_path):
    p = tmp_path / "psgc_2026_q3.csv"
    RAW.dropna(subset=["10-digit PSGC"]).to_csv(p, index=False)
    assert len(load_psgc(p)) == 4
