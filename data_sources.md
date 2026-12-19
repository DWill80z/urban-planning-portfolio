# Data sources

Large data files are not stored in this repository. This list says where each dataset comes from and how to get it again.

| Dataset | Source | Vintage | Used in | How to get it |
| --- | --- | --- | --- | --- |
| American Community Survey 5-year estimates (tract level) | U.S. Census Bureau, Census API | 2020–2024 | Project 1 | Run `lab01_demographics/lab01_broward_acs.py` with a free [Census API key](https://api.census.gov/data/key_signup.html) |
| Census tract boundaries (cartographic) | U.S. Census Bureau | 2024 | Project 1 | Downloaded automatically by the script (pygris) |
| City boundaries ("places") | U.S. Census Bureau | 2024 | Project 1 | Downloaded automatically in the notebook (pygris) |
| National Flood Hazard Layer, Broward County (`NFHL_12011C`) | FEMA Flood Map Service Center | Effective July 31, 2024; revisions through September 2026 | Project 1 | [msc.fema.gov](https://msc.fema.gov/portal/advanceSearch) → Florida → Broward County → NFHL Data-County |
| Neighborhood names | © OpenStreetMap contributors (ODbL) | Downloaded December 2026 | Project 1 | Downloaded automatically in the notebook (OSMnx) |
| Broward and US benchmark figures | U.S. Census Bureau, QuickFacts | 2020–2024 | Project 1 | [census.gov/quickfacts](https://www.census.gov/quickfacts) |

**Projection:** all analysis uses Florida State Plane East (EPSG:2881, US feet).
