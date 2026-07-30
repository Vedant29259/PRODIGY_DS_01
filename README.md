# PRODIGY_DS_01

## Task
Create a bar chart or histogram to visualize the distribution of a categorical or continuous variable, such as the distribution of ages or genders in a population.

**Dataset:** [Prodigy-InfoTech/data-science-datasets — Task 1](https://github.com/Prodigy-InfoTech/data-science-datasets/tree/main/Task%201)
(World Bank "Population, total" indicator — `SP.POP.TOTL`)

## What I did
- Loaded the World Bank population dataset (`API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv`)
- Cleaned the data using the metadata file to remove regional/income-group aggregates (e.g. "World", "European Union", "Low income") and keep only actual countries
- Used the most recent year available (2024) for analysis
- Created two visualizations:
  1. **Bar chart** — Top 15 most populous countries
  2. **Histogram** — Distribution of population across all 217 countries (log scale, since population is heavily right-skewed)

## Visualizations

### Top 15 Most Populous Countries
![Top 15 population bar chart](top15_population_bar_chart.png)

### Distribution of Country Population
![Population histogram](population_histogram.png)

## Key insights
- India and China are far ahead of the rest, both above 1.4 billion people
- The distribution is heavily right-skewed — most countries have small populations, while a handful of countries account for a disproportionate share of the world's population
- The United States is a distant third at ~340 million, less than a quarter of the top two

## Tools used
- Python
- Pandas (data cleaning)
- Matplotlib (visualization)

## How to run
```bash
pip install pandas matplotlib
python task1_population_distribution.py
```

## Files
- `task1_population_distribution.py` — analysis and chart generation script
- `top15_population_bar_chart.png` — bar chart output
- `population_histogram.png` — histogram output
