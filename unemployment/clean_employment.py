import pandas as pd
from pathlib import Path

# Read original Excel dataset
folder = Path(__file__).resolve().parent

file = Path.home() / "Downloads" / (
    "lfsi_emp_a__custom_24955448_spreadsheet (1).xlsx"
)

df = pd.read_excel(file, sheet_name="Sheet 1", header=None)

# Extract years and employment rates
years = df.iloc[10, 1::2].astype(int).tolist()

data = df.iloc[12:49, [0] + list(range(1, 21, 2))].copy()
data.columns = ["geo"] + years

# EEA countries and their Eurostat codes
country_codes = {
    "Austria": "AT",
    "Belgium": "BE",
    "Bulgaria": "BG",
    "Croatia": "HR",
    "Cyprus": "CY",
    "Czechia": "CZ",
    "Denmark": "DK",
    "Estonia": "EE",
    "Finland": "FI",
    "France": "FR",
    "Germany": "DE",
    "Greece": "EL",
    "Hungary": "HU",
    "Iceland": "IS",
    "Ireland": "IE",
    "Italy": "IT",
    "Latvia": "LV",
    "Lithuania": "LT",
    "Luxembourg": "LU",
    "Malta": "MT",
    "Netherlands": "NL",
    "Norway": "NO",
    "Poland": "PL",
    "Portugal": "PT",
    "Romania": "RO",
    "Slovakia": "SK",
    "Slovenia": "SI",
    "Spain": "ES",
    "Sweden": "SE"
}

# Keep only EEA countries
data = data[data["geo"].isin(country_codes)].copy()

# Replace country names with codes
data["geo"] = data["geo"].map(country_codes)

# Convert employment rates into numerical values
data[years] = data[years].apply(pd.to_numeric, errors="coerce")

# Sort by country code
data = data.sort_values("geo").reset_index(drop=True)

# Validate dataset
assert data.shape == (29, 11)
assert data.isna().sum().sum() == 0
assert data["geo"].is_unique

# Save cleaned dataset
data.to_csv(folder / "employment_eea_clean.csv", index=False)

print(data)
print("Dataset shape:", data.shape)