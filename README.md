# Inflation and Socio-Economic Indicators in the EEA, 2016–2025

Workshop project on whether national inflation in the European Economic Area moves with education, employment and urban deprivation. All data comes from Eurostat and covers 28 EEA countries from 2016 to 2025.

## 👉 Start here: [`report.ipynb`](report.ipynb)

The report is the main deliverable. It contains the methodology, correlation heatmaps (between and within countries) and the key findings.

## Data

| Indicator | Source (Eurostat) |
|---|---|
| Inflation: HICP all-items, annual average rate of change | `prc_hicp_ainr` |
| Tertiary education, share of population aged 25–64 | `edat_lfse_03` |
| Employment rate | Eurostat LFS |
| Severe material and social deprivation rate in cities | `ilc_mddd23` |

## Repository structure

    report.ipynb            main analysis and results
    01_cleaning/hicp/       HICP cleaning scripts
    education/              education data and cleaning script
    Material Deprivation/   deprivation data and cleaning script
    data/                   cleaned datasets used by the report

## Reproduce

    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    jupyter notebook report.ipynb

## Authors

- Mikhail Aleinikov
- Anastasiia Rastegaeva
- Taras Halai
- Denys Petrenko