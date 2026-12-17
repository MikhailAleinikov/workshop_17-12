import pandas as pd

df = pd.read_csv("estat_ilc_mddd23.tsv", sep="\t")
df.columns = df.columns.str.strip()

meta_col = df.columns[0]
df[["freq", "unit", "deg_urb", "geo"]] = df[meta_col].str.split(",", expand=True)

eea_countries = [
    "AT",
    "BE",
    "BG",
    "CY",
    "CZ",
    "DE",
    "DK",
    "EE",
    "EL",
    "ES",
    "FI",
    "FR",
    "HR",
    "HU",
    "IE",
    "IS",
    "IT",
    "LI",
    "LT",
    "LU",
    "LV",
    "MT",
    "NL",
    "NO",
    "PL",
    "PT",
    "RO",
    "SE",
    "SI",
    "SK",
]
df = df[
    (df["deg_urb"] == "DEG1") & (df["unit"] == "PC") & (df["geo"].isin(eea_countries))
]

years = [str(y) for y in range(2016, 2026)]
df_table = df[["geo"] + years].copy()

for y in years:
    df_table[y] = pd.to_numeric(
        df_table[y].astype(str).str.strip().str.extract(r"^([0-9.]+)", expand=False),
        errors="coerce",
    )

df_table = df_table.dropna().sort_values("geo").reset_index(drop=True)
df_table.to_csv("estat_ilc_mddd23_cities_table.csv", index=False)

print(df_table.to_string(index=False))
