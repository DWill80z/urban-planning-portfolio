"""
Lab 1: Broward County census tract profile
Source: American Community Survey (ACS) 2020-2024 5-year estimates, via the Census API.

Run from Terminal:
    conda activate planning
    cd ~/urban-planning-portfolio/lab01_demographics
    python lab01_broward_acs.py

Output: ~/urban-planning-portfolio/data/processed/broward_tracts_acs2024.gpkg
        (open it in QGIS; projection EPSG:2881, Florida State Plane East, US feet)
"""
import os
from pathlib import Path

import pandas as pd
import requests
from pygris import tracts

YEAR = 2024                 # ACS 2020-2024 5-year
STATE, COUNTY = "12", "011"  # Florida, Broward County
OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"
OUT_FILE = OUT_DIR / "broward_tracts_acs2024.gpkg"

# ACS variables -> readable column names
VARS = {
    "B01001_001E": "pop_total",
    "B19013_001E": "med_income",      # median household income
    "B19013_001M": "med_income_moe",  # its margin of error
    "B25070_001E": "renter_hh",       # renter households (rent as % of income table)
    "B25070_007E": "rb_30_35",
    "B25070_008E": "rb_35_40",
    "B25070_009E": "rb_40_50",
    "B25070_010E": "rb_50_plus",
    "B25070_011E": "rb_not_computed",
    "B08201_001E": "hh_total",
    "B08201_002E": "hh_no_car",
    "B03002_001E": "race_total",
    "B03002_003E": "nh_white",        # non-Hispanic White alone
    # Wealth stand-ins and housing costs
    "B25077_001E": "med_home_value",  # median value of owner-occupied homes
    "B25064_001E": "med_rent",        # median gross rent (monthly, incl. utilities)
    "B19001_001E": "hh_income_total", # households in the income distribution table
    "B19001_017E": "hh_200k_plus",    # households earning $200,000 or more
}
# Age bands in B01001 (male + female)
AGE_65_PLUS = [f"B01001_{i:03d}E" for i in [*range(20, 26), *range(44, 50)]]
AGE_UNDER_18 = [f"B01001_{i:03d}E" for i in [*range(3, 7), *range(27, 31)]]


def fetch_acs(fields, key):
    """Download tract-level ACS data for Broward County as a DataFrame."""
    url = f"https://api.census.gov/data/{YEAR}/acs/acs5"
    params = {
        "get": ",".join(["NAME", *fields]),
        "for": "tract:*",
        "in": f"state:{STATE} county:{COUNTY}",
        "key": key,
    }
    r = requests.get(url, params=params, timeout=120)
    r.raise_for_status()
    rows = r.json()
    return pd.DataFrame(rows[1:], columns=rows[0])


def share(numerator, denominator):
    """Percentage, left blank where the denominator is zero or missing."""
    return (100 * numerator / denominator.where(denominator > 0)).round(1)


def main():
    key = os.environ.get("CENSUS_API_KEY")
    if not key:
        raise SystemExit("CENSUS_API_KEY is not set. Run: source ~/.zshrc")

    fields = [*VARS, *AGE_65_PLUS, *AGE_UNDER_18]
    df = fetch_acs(fields, key)

    # Numbers arrive as text; the Census codes missing values as large negatives
    for col in fields:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype(float)
        df.loc[df[col] < 0, col] = float("nan")
    df = df.rename(columns=VARS)
    df["GEOID"] = df["state"] + df["county"] + df["tract"]

    # Indicators (percentages, not counts)
    burdened = df[["rb_30_35", "rb_35_40", "rb_40_50", "rb_50_plus"]].sum(axis=1)
    df["pct_rent_burden"] = share(burdened, df["renter_hh"] - df["rb_not_computed"])
    df["pct_no_car"] = share(df["hh_no_car"], df["hh_total"])
    df["pct_65_plus"] = share(df[AGE_65_PLUS].sum(axis=1), df["pop_total"])
    df["pct_under_18"] = share(df[AGE_UNDER_18].sum(axis=1), df["pop_total"])
    df["pct_poc"] = share(df["race_total"] - df["nh_white"], df["race_total"])

    # Wealth: share of top-earning households
    df["pct_200k_plus"] = share(df["hh_200k_plus"], df["hh_income_total"])
    # The gap between incomes and housing costs:
    #   rent_to_income  = a year of the median rent as a % of the median household income
    #   value_to_income = how many years of median income the median home costs
    df["rent_to_income"] = share(df["med_rent"] * 12, df["med_income"])
    df["value_to_income"] = (df["med_home_value"] / df["med_income"].where(df["med_income"] > 0)).round(1)

    # Reliability of median income: coefficient of variation (CV) above 30% = use with caution
    df["income_cv"] = (100 * (df["med_income_moe"] / 1.645) / df["med_income"]).round(1)
    df["income_reliable"] = df["income_cv"] <= 30

    keep = ["GEOID", "NAME", "pop_total", "med_income", "med_income_moe", "income_cv",
            "income_reliable", "pct_rent_burden", "pct_no_car", "pct_65_plus",
            "pct_under_18", "pct_poc", "med_home_value", "med_rent", "pct_200k_plus",
            "rent_to_income", "value_to_income", "renter_hh", "hh_total"]
    df = df[keep]

    # Tract boundaries (cartographic boundary version clips water, so maps look cleaner)
    geo = tracts(state=STATE, county=COUNTY, year=YEAR, cb=True)[["GEOID", "geometry"]]
    gdf = geo.merge(df, on="GEOID", how="left").to_crs(2881)
    gdf = gdf[gdf["pop_total"].fillna(0) > 0]  # drop empty water/wetland tracts

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    gdf.to_file(OUT_FILE, layer="tracts_acs", driver="GPKG")

    # Quick check in Terminal
    print(f"Saved {len(gdf)} populated tracts to {OUT_FILE}")
    print(f"Population: {int(gdf['pop_total'].sum()):,}")
    print(f"Tracts with unreliable income estimates (CV > 30%): {(~gdf['income_reliable']).sum()}")
    print("\nTract-level indicators (median across tracts):")
    print(gdf[["med_income", "med_home_value", "med_rent", "pct_200k_plus", "rent_to_income",
               "value_to_income", "pct_rent_burden", "pct_no_car", "pct_poc"]]
          .median().round(1).to_string())


if __name__ == "__main__":
    main()
