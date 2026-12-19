# Decoda W. · Urban Planning Spatial Analysis

**Spatial analyst moving into urban planning · Broward County, Florida**

I use GIS and Python to turn public data into maps and findings that planners can act on. My work focuses on one place, Broward County, Florida, home to nearly 2 million people, so each project builds on the one before it.

Every project here includes:
- **Maps** made in QGIS, ready for a report or presentation
- **Code** that anyone can rerun to check the results
- **A written finding** in plain language, with its limits stated honestly

## Featured project: Where Is the Wealth in Broward County?

![Median household income by census tract, Broward County](lab01_demographics/maps/map1_median_income.png)

**Broward's wealth sits in the western suburbs and along the coast, while housing costs strain incomes almost everywhere.**

- **Wealth is concentrated.** Parkland, Southwest Ranches and Weston have median tract incomes above $150,000, about twice the county's $76,667.
- **Housing costs outpace incomes.** Broward households earn about 4% less than the US median but pay about 35% more in rent. In 58% of tracts, a year of median rent takes more than 30% of median income.
- **Flood risk reaches every tract.** The wealthiest tracts have a median of 48% of their land in a FEMA high-risk flood zone, compared with 34% for the most rent-burdened tracts.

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
