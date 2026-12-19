# Where Is the Wealth in Broward County?

**Lab 1 · Neighborhood demographic profile · Broward County, Florida**

Tools: Python (geopandas, pandas, matplotlib, OSMnx) in Google Colab, QGIS · Data: ACS 2020–2024 5-year estimates, FEMA National Flood Hazard Layer

![Median household income by census tract, Broward County](maps/map1_median_income.png)

## Key findings

- **Broward households earn about 4% less than the US median, yet pay about 35% more in rent and 25% more for homes.**
- **Housing is a stretch even in the middle.** In the median tract, a year of median rent equals 31.2% of median income, past the 30% affordability line, and 64% of renters are cost-burdened. Across the county, 229 of the 398 tracts with an estimate (58%) are past the line. The gap is narrowest in the western suburbs and widest through the center and east.
- **Wealth concentrates in two zones:** the western suburbs (Parkland, Southwest Ranches and Weston have median tract incomes above $150,000), and a narrow coastal strip on the county's eastern edge. That strip covers the beachfront and waterfront neighborhoods between the Atlantic Ocean and the Intracoastal Waterway, roughly east of U.S. 1, made up largely of small coastal towns. Hallandale Beach, at the southern end of the coast, is the exception. Lower incomes form a central band; Lauderhill and Lauderdale Lakes are under $53,000.
- **A city's average can hide its extremes.** On average, Fort Lauderdale looks middle-income: its median tract earns $90,000, well below Weston ($152,286) or Parkland ($168,903). Yet it ties Pembroke Pines for the most wealthy neighborhoods in the county, with 13 of Broward's 83 top-fifth tracts. Fort Lauderdale is large and mixed: affluent neighborhoods along the coast and waterways sit beside lower-income neighborhoods inland, and the average blends them into a misleading middle. Small, uniformly wealthy suburbs like Weston post higher averages but hold fewer top tracts. This is why the analysis maps neighborhoods, not just cities.
- **Homes are worth most where incomes are highest, and along the whole coast.** Median home values mirror the income map in the western suburbs, but the coastal edge stays in the top value class almost the entire length of the county, even where incomes are mixed. Along the coast, what residents *own* outpaces what they *earn*.
- **Flood risk reaches across Broward, but it leans toward wealth.** In the typical tract, 43% of the land lies in a FEMA high-risk flood zone. The wealthiest fifth of tracts are more exposed (median 48%), while tracts where rent takes more than 40% of median income are less exposed (median 34%). A subset of the most rent-burdened tracts is heavily exposed, though, so those neighborhoods face high housing costs and high flood risk at once.
- **The finding holds, with one caution.** Twenty-eight tracts (7%) have income estimates too uncertain to rely on. Leaving them out moves the median tract income by only 2.5%, from $76,667 to $78,606, so the overall pattern stands. But the median rises when they're removed, which shows the less certain estimates fall mostly in tracts with lower median incomes. Those are the same communities where accurate data matters most for fair decisions on housing, transit and public services.

## Question

Where is the wealth in Broward, how wide is the gap between incomes and housing costs, and do wealthy and struggling neighborhoods face the same flood risk?

Four maps answer it: median household income (Map 1), median home value (Map 2), rent as a share of income (Map 3) and the share of each tract in a FEMA high-risk flood zone (Map 4).

## Data

| Item | Detail |
| --- | --- |
| Source | U.S. Census Bureau, American Community Survey (ACS) 2020–2024 5-year estimates, via the Census API |
| Geography | 416 populated census tracts, Broward County (FIPS 12011), 2024 cartographic boundaries |
| Population covered | 1,977,129 |
| Census tables | Five ACS tables; see the key below |
| Flood zones | FEMA National Flood Hazard Layer, Broward County (NFHL_12011C), effective July 31, 2024, with map revisions through September 2026 |
| Place names | Census 2024 city boundaries; neighborhood names from OpenStreetMap |
| Projection | Florida State Plane East, EPSG:2881 |

### Key to the Census tables

Each code is an American Community Survey table ID. Searching a code at [data.census.gov](https://data.census.gov) opens the original table.

| Code | Table | What it measures | Used in |
| --- | --- | --- | --- |
| B19013 | Median household income | The income of the middle household in each tract | Map 1 |
| B25077 | Median value (owner-occupied housing units) | What the middle owner-occupied home is worth | Map 2 |
| B25064 | Median gross rent | Monthly rent plus utilities for the middle rental unit | Map 3 |
| B19001 | Household income in the past 12 months | Households in each income range, used for the share earning $200K or more | Wealth stand-ins |
| B25070 | Gross rent as a percentage of household income | How many renters pay 30% or more of their income on rent | Rent burden (64%) |

The census does not measure wealth (savings, investments) directly, so this analysis uses three stand-ins: **median household income** (what people earn), **median home value** (what they own) and the **share of households earning $200K+** (where the top earners live).

## Method

1. **Downloaded the data with Python.** `lab01_broward_acs.py` pulls the ACS tables from the Census API, calculates percentages and ratios, joins them to tract boundaries and saves one map-ready GeoPackage. Anyone can rerun it to reproduce the results.
2. **Built two gap measures:** *rent-to-income* (a year of median rent as a % of median income) and *value-to-income* (how many years of median income the median home costs).
3. **Checked reliability.** For each tract I computed the coefficient of variation (CV) of median income. 27 tracts have a CV above 30% and are flagged as unreliable. One more tract has no income estimate, so 28 tracts (7%) are left out of the reliable set.
4. **Ran a robustness check:** recalculated the median with and without the unreliable tracts.
5. **Mapped income** in QGIS and Python, using 5 equal-count classes (quantiles), with the unreliable tracts hatched. I chose a purple-red ramp because a light green one hid the tract boundaries.
6. **Added place names with spatial joins.** Each tract was matched to the city boundary it falls inside, and to the nearest OpenStreetMap neighborhood within one mile. Tracts with no neighborhood match (292 of 416) are labeled by city.
7. **Benchmarked against official figures** for Broward County and the US.
8. **Measured flood exposure.** I filtered FEMA's flood zones to the Special Flood Hazard Area (`SFHA_TF = T`), repaired invalid geometries, and used QGIS Overlap analysis to calculate the percent of each tract's land inside a high-risk zone.
9. **Tested a hypothesis** formed by comparing the maps: that wealthier tracts face more flood risk than rent-burdened ones. I compared the flood exposure of the wealthiest fifth of tracts, the tracts where rent exceeds 40% of income, and the county as a whole.

## Exploratory data analysis (Python, Google Colab)

Before mapping, I explored the data in a Colab notebook, `lab01_broward_wealth.ipynb`. Each step has a short note on what it does and why.

| Step | What it checked | What it found |
| --- | --- | --- |
| Distribution | How tract incomes are spread (histogram, colored by map class) | Skewed right: most tracts sit between $50K and $100K, with a long tail past $200K |
| Reliability | Coefficient of variation for every tract's income estimate | 28 tracts (7%) unreliable, mostly in tracts with lower median incomes |
| Robustness | Median with and without the unreliable tracts | Moves only 2.5%, so the pattern holds |
| Missing values | Nulls per column, and how to handle each | Income gaps left as gaps (never filled with 0); missing neighborhood names filled with the city |
| Place names | Spatial joins to Census cities and OpenStreetMap neighborhoods | Every tract labeled: 124 by neighborhood, 292 by city |
| Comparisons | Median income by city (bar chart); cities holding the top-fifth tracts (donut chart) | Western suburbs lead on averages, but large mixed cities hold the most top tracts |
| Benchmarks | Broward vs. the US, calculated in code | Income −4%, home value +25%, rent +35% |

Every number in this write-up is calculated in code, not typed by hand, so the analysis can be rerun end to end.

## Findings

### 1. Where the wealth is

- **The median tract has a median household income of $76,667.** That's within $1,000 of the official countywide median ($77,633), which confirms the tract data lines up with the published figure.
- **The highest-income fifth of tracts sits in the western suburbs and along the coast.** Lower incomes form a band through the central and eastern part of the county, inland from the coast.
- **Incomes are skewed right.** Most tracts sit between about $50,000 and $100,000, peaking just below $80,000, while a long tail of tracts reaches past $200,000. A small number of very high-income tracts sit far above everyone else.

![How Broward's tracts are spread across income levels](maps/chart_income_distribution.png)

### 2. Which cities hold it

![Median tract income by city](maps/chart_income_by_city.png)

![Cities holding Broward's top-fifth income tracts](maps/chart_wealth_by_city.png)

- **The western suburbs lead.** The highest median tract incomes are in **Parkland ($168,903)**, **Southwest Ranches ($165,592)**, **Weston ($152,286)** and **Cooper City ($124,485)**. The first three are about twice the countywide median tract ($76,667).
- **The central band trails.** The lowest are **Lauderhill ($47,621)**, **Hallandale Beach ($49,662)**, **Pembroke Park ($51,188)** and **Lauderdale Lakes ($52,449)**, under two-thirds of the median tract.
- **Big, mixed cities hold much of the top tier.** Of the 83 highest-income tracts, **Fort Lauderdale** and **Pembroke Pines** hold 13 each (16% apiece), followed by **Weston (9)**, **Coral Springs (8)** and **Miramar (7)**. Fort Lauderdale's median tract is only $90,000, mid-pack, yet it ties for the most top-fifth tracts. Its affluent coastal and waterfront neighborhoods sit beside lower-income inland ones, and the city-wide average blends them into a misleading middle.
- **A coastal exception:** **Hallandale Beach** is on the coast but ranks near the bottom on income. That likely reflects a large retiree population: low *incomes* can still come with substantial *assets*, which is a reminder that income is only a stand-in for wealth.

Some cities, such as Parkland (4 tracts) and Southwest Ranches (3), have few tracts, so their medians rest on small numbers. Cities with fewer than 3 tracts are left out of the bar chart.

### 3. What homes are worth

![Median home value by census tract](maps/map2_median_home_value.png)

**Home values follow the same broad pattern as income.** The western suburbs and the coast hold the highest values, and the central band the lowest. The median tract's home value is $402,450, and the top class starts at $586,700. One difference stands out: the coastal edge stays in the top value class almost the entire length of the county, while incomes along the coast are more mixed. In those tracts, what residents *own* outpaces what they *earn*, a pattern consistent with long-time owners and retirees. Four tracts have no estimate because too few homes there are owner-occupied.

The Census caps reported home values at $2,000,000, so values in the top class may be higher than shown.

### 4. The rent gap

![Rent gap by census tract: a year of median rent as a % of median household income](maps/map3_rent_gap.png)

**The rent gap follows the income map in reverse.** In the western suburbs, a year of median rent takes 30% or less of median household income, because high incomes offset high rents. Moving east, the share climbs past the 30% affordability line. The darkest tracts cluster through the center and east of the county, including the northeast and southeast corners. Only a thin strip right along the ocean stays lighter. **229 of the 398 tracts with an estimate (58%) are past the line;** 18 tracts have no estimate and are left blank.

This map uses fixed breaks around the 30% standard rather than quantiles, so every tract in the three darkest shades is over the affordability line.

It compares the median rent with the median income of *all* households, including homeowners, who often earn more than renters. So it likely understates the squeeze renters actually face; the rent burden measure below (64% of renters cost-burdened in the median tract) counts renters directly.

### 5. Flood risk

![Share of each tract in a FEMA high-risk flood zone](maps/map4_flood_exposure.png)

**Flood risk reaches across Broward, but it leans toward wealth.** Comparing the maps suggested a hypothesis: that higher-income areas, on the coast and in parts of the western suburbs, face more flood risk, while the inland areas where rent takes more than 30% of income face less. Measuring it showed the hypothesis is **partly supported**.

| Group | Tracts | Mean % of land in high-risk zone | Median % |
| --- | --- | --- | --- |
| Wealthiest fifth (median income $109,265+) | 84 | 50.2% | 48.4% |
| All tracts | 416 | 47.3% | 43.2% |
| Rent over 40% of median income | 73 | 45.2% | 34.2% |

- **Supported:** the wealthiest tracts are more exposed than the county as a whole (median 48% vs. 43%), and the typical rent-burdened tract is less exposed (median 34%).
- **Not supported:** that rent-burdened areas face little risk. Their mean (45%) is close to the county's (47%), because a subset of these tracts is heavily exposed. Those neighborhoods face high housing costs and high flood risk at once.
- **No tract is free of risk.** Every tract has at least some land in a high-risk zone (minimum 0.23%).
- **The darkest areas** run along the coast and across the south and southwest of the county; the north-central area has the least high-risk land.

FEMA maps show the official high-risk zones used for flood insurance. They don't capture all heavy-rain street flooding, which can affect inland neighborhoods too.

### 6. How Broward compares with the US

![Broward vs. the US, indexed to US = 100](maps/chart_broward_vs_us.png)

| Measure (ACS 2020–2024) | Broward County | United States | Difference |
| --- | --- | --- | --- |
| Median household income | $77,633 | $80,734 | −4% |
| Median home value | $414,600 | $332,700 | +25% |
| Median monthly gross rent | $1,907 | $1,413 | +35% |
| A year of rent as a % of income | 29.5% | 21.0% | at the 30% affordability line |
| Home value in years of income | 5.3 | 4.1 | rule of thumb is about 3 |

Nationally, nearly half of renter households are cost-burdened. In the median Broward tract, it's **64%**.

### 7. The gap inside Broward (median tract)

| Measure | Value | Benchmark |
| --- | --- | --- |
| Median home value | $402,450 | |
| Median monthly rent | $1,934 | |
| Households earning $200K+ | 8.4% | |
| A year of rent as a % of income | 31.2% | above the 30% line |
| Home value in years of income | 5.0 | about 3 is affordable |
| Renters who are cost-burdened | 64.4% | about 49% nationally |

### 8. Robustness check

![Tract incomes, reliable vs. unreliable estimates](maps/chart_reliability.png)

| | Median tract income |
| --- | --- |
| All 416 tracts | $76,667 |
| 388 reliable tracts only | $78,606 |
| Difference | +$1,939 (+2.5%) |

Leaving out the unreliable tracts barely moves the result, so the pattern holds. But the median moves *up* when they're removed, and it could only rise if most of the removed tracts sat below it. The less certain estimates fall mostly in tracts with lower median incomes, where decisions on housing, transit and public services depend most on accurate data. Results for those tracts should be confirmed with local sources before they guide decisions.

## What this means for planning

Broward's wealth is not in one place, and neither is its risk. The coast and the western suburbs are both high-income, and both carry above-average flood exposure. The inland middle is squeezed by housing costs in a county where even the typical neighborhood is past the affordability line. Two implications follow. First, affordability policy can't target a few pockets: the pressure is countywide and sharpest for renters. Second, the tracts that combine high rent burden with high flood exposure deserve priority, because households there have the least cushion to absorb either shock.

## Limitations

- Income and home value are stand-ins for wealth. They don't capture savings, investments or debt.
- ACS income is self-reported, and every figure is a survey estimate with a margin of error.
- 28 tracts (7%) have unreliable income estimates, mostly lower-income ones.
- Tract figures are medians that hide differences within each tract.
- The tract medians are medians *of* medians, not countywide figures.
- Quantile classes give each color the same number of tracts, so the dollar gaps between classes are unequal.
- OpenStreetMap neighborhood names are volunteer-made, and only 124 of 416 tracts matched one.
- Flood exposure measures the share of a tract's *land* in a high-risk zone, not the share of *people* or homes. A tract can be mostly flood-zone parkland with few residents in harm's way.
- FEMA zones show regulatory flood risk today. They don't model future sea level rise or all rain-driven flooding.

## Next steps

- Weight flood exposure by population or housing units, so the measure reflects people rather than land.
- Identify the specific tracts that combine high rent burden with high flood exposure, and name the neighborhoods.
- Add sea level rise projections to show how exposure may change.

## Files

| File | What it is |
| --- | --- |
| `lab01_broward_acs.py` | Reproducible data download and indicator calculations |
| `lab01_broward_wealth.ipynb` | Colab notebook: exploratory analysis, robustness check, charts, place names and benchmarks |
| `maps/map1_median_income.png` … `map4_flood_exposure.png` | The four finished maps (QGIS print layouts) |
| `maps/chart_*.png` | Charts from the Colab notebook |

## Sources

- U.S. Census Bureau, American Community Survey 2020–2024 5-year estimates (Census API; QuickFacts for Broward County and the US)
- U.S. Census Bureau, 2024 cartographic boundary files (census tracts and places)
- FEMA National Flood Hazard Layer, Broward County (NFHL_12011C), effective July 31, 2024, via the FEMA Flood Map Service Center
- National renter cost burden: Congressional Research Service, *Housing Cost Burdens in 2024: In Brief* (R48945)
- Neighborhood names © OpenStreetMap contributors, available under the Open Database License (ODbL)
