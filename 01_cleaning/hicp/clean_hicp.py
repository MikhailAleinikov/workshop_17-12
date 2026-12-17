from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "HICP" / "hicp_raw.csv"
OUT = ROOT / "data" / "HICP" / "hicp_clean.csv"

# EEA = EU27 + Iceland, Liechtenstein, Norway (Eurostat uses EL for Greece)
EU27 = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR",
        "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]
EEA = EU27 + ["IS", "LI", "NO"]

COLUMNS = {
    "geo": "geo",
    "Geopolitical entity (reporting)": "country",
    "coicop18": "coicop",
    "Classification of individual consumption by purpose (COICOP) - 2018": "category",
    "unit": "unit",
    "TIME_PERIOD": "year",
    "OBS_VALUE": "value",
}
UNIT_NAMES = {"INX_A_AVG": "index", "RCH_A_AVG": "rate"}


def main():
    df = pd.read_csv(RAW, dtype=str, usecols=COLUMNS.keys()).rename(columns=COLUMNS)

    df = df[df["geo"].isin(EEA)]
    missing = sorted(set(EEA) - set(df["geo"]))
    if missing:
        print(f"Not in raw file: {missing}")

    df["year"] = df["year"].astype(int)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df["unit"] = df["unit"].map(UNIT_NAMES)

    # one row per country x category x year, index and rate side by side
    clean = (df.pivot_table(index=["geo", "country", "coicop", "category", "year"],
                            columns="unit", values="value", aggfunc="first")
               .reset_index()
               .sort_values(["geo", "coicop", "year"])
               .reset_index(drop=True))
    clean.columns.name = None

    dupes = df.duplicated(["geo", "coicop", "unit", "year"]).sum()
    assert dupes == 0, f"{dupes} duplicate observations in raw file"

    clean.to_csv(OUT, index=False)
    print(f"{OUT.relative_to(ROOT)}: {len(clean)} rows, "
          f"{clean['geo'].nunique()} countries, "
          f"{clean['year'].min()}-{clean['year'].max()}")
    print(clean.isna().sum()[lambda s: s > 0].to_string())


if __name__ == "__main__":
    main()