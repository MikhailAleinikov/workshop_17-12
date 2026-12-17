import pandas as pd
import matplotlib.pyplot as plt

# 1. read: tab-separated file
raw = pd.read_csv("education.tsv", sep="\t")

# 2. the first column packs several codes like "A,PC,T,Y25-64,ED5-8,AT" -> split them
first = raw.columns[0]
keys = first.split("\\")[0].split(",")
raw[keys] = raw[first].str.split(",", expand=True)

# 3. keep tertiary, age 25-64, both sexes
raw = raw[(raw["isced11"] == "ED5-8") & (raw["age"] == "Y25-64") & (raw["sex"] == "T")]

# 4. wide -> long: one row per country+year
years = [c for c in raw.columns if c.strip().isdigit()]
df = raw.melt(id_vars="geo", value_vars=years, var_name="year", value_name="tertiary_pct")

# 5. clean: strip spaces and flags (": " = missing, "33.2 b" -> 33.2)
df["year"] = df["year"].str.strip().astype(int)
df["tertiary_pct"] = pd.to_numeric(df["tertiary_pct"].str.extract(r"([\d.]+)")[0], errors="coerce")
df = df[df["year"] >= 2016].dropna()
eea = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","EL","HU","IE","IT",
        "LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE", "IS","LI","NO"]
df = df[df["geo"].isin(eea)]
df.to_csv("education_clean.csv", index=False)
print(df.head())

# 6. chart for the latest year
latest = df[df["year"] == df["year"].max()].sort_values("tertiary_pct")
latest.plot.barh(x="geo", y="tertiary_pct", figsize=(7, 9), legend=False)
plt.title(f"Tertiary education, age 25-64 ({df['year'].max()})")
plt.tight_layout(); plt.savefig("education_latest.png")

change = df.pivot(index="geo", columns="year", values="tertiary_pct")
change = (change[change.columns.max()] - change[2016]).sort_values()
change.plot.barh(figsize=(7, 9))
plt.title("Change in tertiary education since 2016 (pp)")
plt.tight_layout(); plt.savefig("education_change.png")
print(df["geo"].unique(), df["geo"].nunique())
wide = df.pivot(index="geo", columns="year", values="tertiary_pct")
print(wide)
wide.to_csv("education_wide.csv")
