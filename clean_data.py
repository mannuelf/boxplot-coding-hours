"""
Cleans the CoffeeAndCode survey data for Tableau.

Outputs:
  CoffeeAndCode_clean.csv / .xlsx   full cleaned dataset
  CoffeeAndCode_summary.xlsx        per-coffee-type summary for the bubble chart

Usage: python clean_data.py
"""

import os
import pandas as pd

# Merge the five age brackets into three, the labels are age-bracket proxies only.
AGE_MAP = {
    'Under 18': 'Junior (Under 30)',
    '18 to 29': 'Junior (Under 30)',
    '30 to 39': 'Mid-Career (30-39)',
    '40 to 49': 'Senior (40+)',
    '50 to 59': 'Senior (40+)',
    '': '',
}


def clean_dataset(input_file, output_file):
    df = pd.read_csv(input_file, keep_default_na=False)

    # Strip carriage returns and stray whitespace so Tableau doesn't read "Male" and "Male " as two categories.
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].str.replace('\r', '').str.strip()

    df = df.replace('NA', '')

    df['AgeGroup'] = df['AgeRange'].map(AGE_MAP)

    df.to_csv(output_file, index=False)
    df.to_excel(output_file.replace('.csv', '.xlsx'), index=False)

    print(f"Cleaned {len(df)} records -> {output_file}")
    print(df['AgeGroup'].value_counts(dropna=False))

    return df


def build_summary(df, output_file):
    # Keep only coffee types with at least 5 responses
    counts = df['CoffeeType'].value_counts()
    valid_types = counts[counts >= 5].index
    df = df[df['CoffeeType'].isin(valid_types)]
    print(f"Excluded coffee types (n < 5): {counts[counts < 5].index.tolist()}")

    dominant = (
        df.groupby('CoffeeType')['CodingWithoutCoffee']
        .agg(lambda x: x.mode().iloc[0])
        .rename('DominantDependency')
    )

    summary = (
        df.groupby('CoffeeType')
        .agg(
            MeanCodingHours=('CodingHours', 'mean'),
            MeanCupsPerDay=('CoffeeCupsPerDay', 'mean'),
            Count=('CoffeeType', 'count'),
        )
        .round(2)
        .join(dominant)
        .reset_index()
    )

    summary.to_excel(output_file, index=False)
    print(f"Summary -> {output_file}")
    print(summary.to_string(index=False))


if __name__ == '__main__':
    base_path = os.path.dirname(os.path.abspath(__file__))
    input_csv = os.path.join(base_path, 'CoffeeAndCode.csv')
    output_csv = os.path.join(base_path, 'CoffeeAndCode_clean.csv')
    summary_xlsx = os.path.join(base_path, 'CoffeeAndCode_summary.xlsx')

    df = clean_dataset(input_csv, output_csv)
    build_summary(df, summary_xlsx)
