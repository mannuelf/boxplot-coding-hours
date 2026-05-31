# Project 1 — CoffeeAndCode Static Visualisation

**Due:** 31 May 2026 23:59 | **Task:** One static box plot + design report (1000–1250 words) + data cleaning report

**Live visualisation:** [View on Tableau Public](https://public.tableau.com/views/CoffeetypevsGender/HowDoCodingHoursVaryAcrossCoffeeTypesandGender)

![Coding hours by coffee type and gender](boxplot-coding-hours.png)

## Required Tools

- Python 3.8+
- pandas and openpyxl (`pip install pandas openpyxl`) — openpyxl is needed for the `.xlsx` outputs
- Tableau Public (free account at <https://public.tableau.com>)

## Files

| File | Description |
|---|---|
| `CoffeeAndCode.csv` | Raw dataset (99 rows) |
| `CoffeeAndCode_clean.csv` | Cleaned output |
| `CoffeeAndCode_clean.xlsx` | Cleaned output for Tableau import |
| `CoffeeAndCode_summary.xlsx` | Pre-aggregated summary (supplementary) |
| `clean_data.py` | Cleaning script |

## Running the Script

From the `project_1/` directory:

```bash
pip install pandas openpyxl   # first time only
python clean_data.py
```

This reads `CoffeeAndCode.csv` and overwrites `CoffeeAndCode_clean.csv`,
`CoffeeAndCode_clean.xlsx`, and `CoffeeAndCode_summary.xlsx` with the latest cleaned data.

### Expected Output

```text
Cleaned 100 records -> .../CoffeeAndCode_clean.csv
AgeGroup
Junior (Under 30)     62
Mid-Career (30-39)    29
Senior (40+)           7
                       2
Name: count, dtype: int64
Excluded coffee types (n < 5): ['Double Espresso (Doppio)', 'Americano', '']
Summary -> .../CoffeeAndCode_summary.xlsx
            CoffeeType  MeanCodingHours  MeanCupsPerDay  Count DominantDependency
       American Coffee             7.22            3.09     23          Sometimes
           Caffè latte             5.20            2.00      5          Sometimes
            Cappuccino             5.43            3.14      7          Sometimes
Espresso (Short Black)             5.25            3.50      8          Sometimes
               Nescafe             6.12            1.91     32                Yes
               Turkish             6.84            3.63     19          Sometimes
```

> The 2 blank `AgeGroup` rows are records where `AgeRange` was `"NA"` and correctly resolved to empty after cleaning.

## What the Script Does

1. **Fixes mixed line endings** — strips stray `\r` characters that cause duplicate dimension members in Tableau
2. **Replaces literal `"NA"` strings** — converts them to empty strings so Tableau treats them as nulls
3. **Creates `AgeGroup` column** — bins the sparse 5-level `AgeRange` into three brackets:
   - `Junior (Under 30)` — merges "Under 18" and "18 to 29"
   - `Mid-Career (30-39)` — unchanged
   - `Senior (40+)` — merges "40 to 49" and "50 to 59"

> The career-stage labels are age-bracket proxies for this dataset only and carry no implication about technical ability or seniority.

## Tableau Import

Use `CoffeeAndCode_clean.xlsx` as the data source. After connecting, verify:

- `AgeGroup` has exactly 3 distinct values (not 5+)
- `CoffeeType` has 8 distinct values (no `NA` entry)
