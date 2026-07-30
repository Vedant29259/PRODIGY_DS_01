"""
Prodigy InfoTech - Data Science Internship
Task-01: Create a bar chart or histogram to visualize the distribution of a
categorical or continuous variable (World Bank population data, 2024).

Dataset: https://github.com/Prodigy-InfoTech/data-science-datasets/tree/main/Task%201
(World Bank "Population, total" indicator: SP.POP.TOTL)
"""

import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------------
# 1. Load data
# ------------------------------------------------------------------
DATA_FILE = "task1_data/API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv"
META_FILE = "task1_data/Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv"

# The World Bank export has 4 junk header lines before the real header row
df = pd.read_csv(DATA_FILE, skiprows=4)
meta = pd.read_csv(META_FILE)

# ------------------------------------------------------------------
# 2. Clean data
# ------------------------------------------------------------------
# The raw file mixes real countries with regional/income-group aggregates
# (e.g. "World", "European Union", "Low income"). The metadata file marks
# real countries with a non-null "Region" value, so use it to filter them out.
real_country_codes = meta.loc[meta["Region"].notna(), "Country Code"]
countries = df[df["Country Code"].isin(real_country_codes)].copy()

YEAR = "2024"
countries = countries[["Country Name", YEAR]].dropna()
countries = countries.rename(columns={YEAR: "Population"})

# ------------------------------------------------------------------
# 3a. Bar chart — categorical variable (top 15 most populous countries)
# ------------------------------------------------------------------
top15 = countries.sort_values("Population", ascending=False).head(15)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(top15["Country Name"][::-1], top15["Population"][::-1] / 1e6,
                color="#4C72B0")
ax.set_xlabel("Population (millions)")
ax.set_title(f"Top 15 Most Populous Countries ({YEAR})")
ax.bar_label(bars, fmt="%.0f", padding=3)
plt.tight_layout()
plt.savefig("top15_population_bar_chart.png", dpi=150)
plt.close()

# ------------------------------------------------------------------
# 3b. Histogram — continuous variable (distribution of population across
#     all countries, log scale since population is heavily right-skewed)
# ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(countries["Population"], bins=30, color="#DD8452", edgecolor="white",
         log=True)
ax.set_xscale("log")
ax.set_xlabel("Population (log scale)")
ax.set_ylabel("Number of countries (log scale)")
ax.set_title(f"Distribution of Country Population ({YEAR})")
plt.tight_layout()
plt.savefig("population_histogram.png", dpi=150)
plt.close()

print("Charts saved: top15_population_bar_chart.png, population_histogram.png")
print(f"Number of countries analyzed: {len(countries)}")
