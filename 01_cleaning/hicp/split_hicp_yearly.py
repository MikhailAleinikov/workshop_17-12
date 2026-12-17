from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "HICP" / "hicp_raw.csv"
OUT = ROOT / "data" / "HICP" / "yearly"

# EEA = EU27 + Iceland, Liechtenstein, Norway (Eurostat uses EL for Greece)
EU27 = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR",
        "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]
EEA = EU27 + ["IS", "LI", "NO"]

UNIT_NAMES = {"INX_A_AVG": "index", "RCH_A_AVG": "rate"}


def main():
    df = pd.read_csv(RAW, dtype=str)
    df = df.rename(columns={"Geopolitical entity (reporting)": "country",
                            "TIME_PERIOD": "year", "OBS_VALUE": "value"})
    df = df[["geo", "country", "coicop18", "unit", "year", "value"]]
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df["year"] = df["year"].astype(int)

    df = df[df["geo"].isin(EEA)]
    missing = sorted(set(EEA) - set(df["geo"]))
    if missing:
        print(f"Not in raw file: {missing}")

    df["column"] = df["unit"].map(UNIT_NAMES) + "_" + df["coicop18"]
    wide = df.pivot_table(index=["year", "geo", "country"], columns="column",
                          values="value", aggfunc="first").reset_index()
    wide.columns.name = None

    OUT.mkdir(parents=True, exist_ok=True)
    for year, block in wide.groupby("year"):
        block = block.drop(columns="year").sort_values("geo")
        path = OUT / f"hicp_{year}.csv"
        block.to_csv(path, index=False)
        print(f"{path.relative_to(ROOT)}: {len(block)} countries")


if __name__ == "__main__":
    main()