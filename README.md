# Urban Planning Spatial Analysis Portfolio

**Decoda W.** · Spatial analyst in training · Broward County, Florida

I'm building a portfolio of spatial analyses on one place, Broward County, to show how GIS and data can answer the questions planning departments ask about housing, equity and climate risk. Each project starts with a planning question and ends with maps, code and a written finding.

## Projects

| # | Project | Question | Status |
| --- | --- | --- | --- |
| 1 | [**Where Is the Wealth in Broward County?**](lab01_demographics/) | Where is the wealth, how wide is the gap between incomes and housing costs, and do wealthy and struggling neighborhoods face the same flood risk? | ✅ Complete |
| 2 | Land use and zoning capacity | How much land near transit is zoned for single-family homes only? | Planned |
| 3 | Transit walksheds | How many residents can walk to frequent transit in 10 minutes? | Planned |
| 4 | Park and green space equity | Who lacks a park within a 10-minute walk? | Planned |
| 5 | Displacement risk index | Which neighborhoods face both vulnerability and rising housing costs? | Planned |
| 6 | Site suitability | Where are the best sites for new affordable housing? | Planned |
| 7 | Workflow automation | Can a neighborhood profile be rebuilt for any county with one command? | Planned |
| 8 | Interactive story map | Pulling the findings together for a public audience | Planned |

## Featured finding (Project 1)

![Median household income by census tract, Broward County](lab01_demographics/maps/map1_median_income.png)

Broward households earn about 4% less than the US median, yet pay about 35% more in rent and 25% more for homes. In 58% of census tracts with an estimate, a year of median rent takes more than 30% of median income. Flood risk reaches across the county but leans toward wealth: the wealthiest tracts have a median of 48% of their land in a FEMA high-risk flood zone, compared with 34% for the most rent-burdened tracts.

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
├── lab01_demographics/        ← Project 1
│   ├── README.md              ← full write-up
│   ├── lab01_broward_acs.py   ← data download script
│   ├── lab01_broward_wealth.ipynb  ← Colab analysis notebook
│   └── maps/                  ← finished maps and charts
└── data_sources.md            ← where every dataset comes from
```

Large data files are not stored here. Running `lab01_broward_acs.py` with a free Census API key rebuilds the census data, and `data_sources.md` explains where to download the rest.
