from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CLEAN = ROOT / "data" / "HICP" / "hicp_clean.csv"
OUT = ROOT / "data" / "HICP" / "hicp_inflation_total.csv"


def main():
    if not CLEAN.exists():
        raise FileNotFoundError(f"{CLEAN.relative_to(ROOT)} missing - run clean_hicp.py first")

    df = pd.read_csv(CLEAN)
    total = df[df["coicop"] == "TOTAL"]

    wide = total.pivot(index="geo", columns="year", values="rate").sort_index()
    wide.columns.name = None

    wide.to_csv(OUT, sep=";")
    print(f"{OUT.relative_to(ROOT)}: {wide.shape[0]} countries x {wide.shape[1]} years")


if __name__ == "__main__":
    main()