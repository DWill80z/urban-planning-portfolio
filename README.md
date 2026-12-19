# Decoda W. · Urban Planning Spatial Analysis

**Spatial analyst moving into urban planning · Broward County, Florida**

I use GIS and Python to turn public data into maps and findings that planners can act on. My work focuses on one place, Broward County, Florida, home to nearly 2 million people, so each project builds on the one before it.

Every project here includes:
- **Maps** made in QGIS, ready for a report or presentation
- **Code** that anyone can rerun to check the results
- **A written finding** in plain language, with its limits stated honestly

## Featured project: Where Is the Wealth in Broward County?

### Wealth, home values, the rent gap and flood exposure across 416 census tracts

**Broward's wealth sits in the western suburbs and along the coast, housing costs strain incomes almost everywhere, and flood risk reaches every neighborhood.**

| # | Question | Finding | Status |
| --- | --- | --- | --- |
| 1 | Where is the wealth? | Parkland, Southwest Ranches and Weston have median tract incomes above $150,000, about twice the county's $76,667. | ✅ Answered |
| 2 | What are homes worth compared with incomes? | Broward's median home value is 25% above the US median. A typical home costs 5.3 years of income, compared with 4.1 nationally. | ✅ Answered |
| 3 | How much of their income goes to rent? | Households earn about 4% less than the US median but pay about 35% more in rent. In 58% of tracts, a year of median rent takes more than 30% of median income, the standard line for housing cost burden. | ✅ Answered |
| 4 | Do wealthy and lower-income neighborhoods face the same flood risk? | No tract is free of risk. The wealthiest tracts have a median of 48% of their land in a FEMA high-risk flood zone, compared with 34% for the most rent-burdened tracts. | ✅ Answered |

<table>
<tr>
<td width="50%"><img src="lab01_demographics/maps/map1_median_income.png" alt="Map of median household income by census tract"></td>
<td width="50%"><img src="lab01_demographics/maps/map2_median_home_value.png" alt="Map of median home value by census tract"></td>
</tr>
<tr>
<td align="center"><b>1. Where the wealth is</b></td>
<td align="center"><b>2. Home values</b></td>
</tr>
<tr>
<td width="50%"><img src="lab01_demographics/maps/map3_rent_gap.png" alt="Map of rent as a share of income by census tract"></td>
<td width="50%"><img src="lab01_demographics/maps/map4_flood_exposure.png" alt="Map of tract land in FEMA high-risk flood zones"></td>
</tr>
<tr>
<td align="center"><b>3. The rent gap</b></td>
<td align="center"><b>4. Flood exposure</b></td>
</tr>
</table>

**Built with:** Census data for 416 tracts, FEMA flood maps, four QGIS maps and an exploratory analysis in Python.

[Read the full analysis →](lab01_demographics/)

## Skills shown

- **GIS:** QGIS, choropleth mapping, print layouts, spatial joins, overlap analysis, geometry repair, coordinate systems (Florida State Plane East)
- **Python:** pandas, geopandas, matplotlib, OSMnx, Census API, Google Colab
- **Data:** American Community Survey, FEMA National Flood Hazard Layer, OpenStreetMap, data reliability (margins of error), robustness checks
- **Communication:** writing findings for non-technical readers, map design, honest limitations

## Repository layout

```
urban-planning-portfolio/
├── README.md                  ← you are here
├── lab01_demographics/        ← Where Is the Wealth in Broward County?
│   ├── README.md              ← full write-up
│   ├── lab01_broward_acs.py   ← data download script
│   ├── lab01_broward_wealth.ipynb  ← Colab analysis notebook
│   └── maps/                  ← finished maps and charts
└── data_sources.md            ← where every dataset comes from
```

Large data files are not stored here. Running `lab01_broward_acs.py` with a free Census API key rebuilds the census data, and `data_sources.md` explains where to download the rest.

**Next project:** access to frequent transit across Broward County.
