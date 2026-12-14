# NYC Changing Station Availability

**Author:** Ge Wu  
**Course:** QMSS G5072 Python  
**Project Type:** Option B1 – Substantial Data Collection

## Project Links

- [Documentation](https://nycchanging-gw2539.readthedocs.io/en/latest/)
- [TestPyPI](https://test.pypi.org/project/nycchanging-gw2539/)
- [GitHub Repository](https://github.com/wggg2197/nycchanging-gw2539)

## Overview

This package collects and analyzes data on changing station availability
in public restrooms across the five boroughs of New York City.

The project addresses the following research question:

How does the availability of public restroom changing stations vary
across NYC boroughs relative to the population of children under five,
and how sensitive are these comparisons to missing data?

The package combines public restroom records from NYC Open Data with
population estimates from the U.S. Census Bureau. It provides functions
for data collection, cleaning, merging and descriptive analysis.

## Installation

This package requires Python 3.13 or higher.

### Install from TestPyPI

The package is available on [TestPyPI](https://test.pypi.org/project/nycchanging-gw2539/).

First, install the dependencies from PyPI:

```bash
python -m pip install "pandas>=3.1.2" "requests>=2.34.2"
```

Then install the package from TestPyPI:

```bash
python -m pip install --index-url https://test.pypi.org/simple/ --no-deps nycchanging-gw2539==0.1.0
```

### Local Installation

To install the package locally, navigate to the Final_Project directory
and run:

```bash
uv sync --no-editable
```

To start JupyterLab:

```bash
uv run --no-editable jupyter lab
```

## Data Sources

### 1. NYC Open Data – Public Restrooms

- [Dataset](https://data.cityofnewyork.us/d/i7jb-7jku)
- [API Endpoint](https://data.cityofnewyork.us/resource/i7jb-7jku.json)

This dataset contains information about public restroom locations,
operational status, accessibility and changing station availability.

### 2. U.S. Census Bureau

- [American Community Survey API](https://api.census.gov/data/2024/acs/acs5)
- [Table B01001 – Sex by Age](https://api.census.gov/data/2024/acs/acs5/groups/B01001.html)

The project uses the 2020–2024 American Community Survey 5-Year
Estimates to calculate the population of children under five.

The following variables are used:

| Variable | Description |
|---|---|
| B01001_003E | Male population under five |
| B01001_027E | Female population under five |
| state | State FIPS code |
| county | County FIPS code |

## Included Datasets

The package includes three datasets that can be accessed without
an API key or internet connection.

| Dataset | Rows | Description |
|---|---:|---|
| restrooms | 998 | Operational public restroom records |
| population | 5 | Population under five by borough |
| availability | 5 | Borough-level availability and sensitivity analysis |

To load the included datasets:

```python
import nycchanging_gw2539 as nyc

restrooms = nyc.load_data("restrooms")
population = nyc.load_data("population")
availability = nyc.load_data("availability")

print(availability)
```

## API Key

NYC Open Data can be accessed without an API key for the requests
used in this project.

A Census API key is required to collect population data.

1. Request a [Census API key](https://api.census.gov/data/key_signup.html).
2. Follow the instructions in the confirmation email.
3. Set the API key as an environment variable.

In a Jupyter Notebook, run:

```python
import os
from getpass import getpass

os.environ["CENSUS_API_KEY"] = getpass("Enter Census API key: ")
```

Do not save your API key directly in the source code or commit it
to GitHub.

## Data Collection and Reproduction

The following code reproduces the data collection and analysis
using both APIs.

```python
import nycchanging_gw2539 as nyc

# Collect raw data
restrooms = nyc.fetch_restrooms()
acs = nyc.fetch_population()

# Clean both datasets
operational = nyc.clean_restrooms(restrooms)
children = nyc.clean_population(acs)

# Summarize and merge the datasets
station_counts = nyc.summarize_by_borough(operational)
results = nyc.calculate_availability(station_counts, children)

print(results.round(2))
```

The NYC Open Data dataset may change over time. Newly collected
records may therefore differ from the datasets included in this package.

### Updating the Included Datasets

To collect and save updated datasets, run the following command
from the Final_Project directory:

```bash
uv run --no-editable python scripts/update_data.py
```

The script will request a Census API key if one has not already
been set as an environment variable.

It automatically collects data from both APIs, cleans the records,
merges the datasets and saves three CSV files in
`src/nycchanging_gw2539/data/`.

Running this script will overwrite the existing CSV files.
To use the updated datasets with a non-editable installation,
reinstall the package:

```bash
uv sync --no-editable --reinstall-package nycchanging-gw2539
```

## Data Cleaning

The restroom data are filtered to include operational facilities only.
Geographic codes are mapped to the five NYC boroughs.

Changing station information is classified into three categories:

- Yes: At least one changing station is available.
- No: The facility reports no changing station.
- Unknown: Information is missing or unrecognized.

Facilities with changing stations in specific restrooms only are
classified as Yes. The original information is retained in the dataset.

Records with missing borough information are excluded from
borough-level comparisons.

For the Census data, state and county FIPS codes are combined to
identify the five NYC boroughs. Male and female population estimates
under five are added together.

The two datasets are then merged by borough using a one-to-one merge.

## Summary Statistics

The original restroom dataset contained 1,100 records. Of these,
998 were operational and 995 had valid borough information.

| Borough | Yes | No | Unknown | Total | Children Under 5 |
|---|---:|---:|---:|---:|---:|
| Bronx | 132 | 48 | 2 | 182 | 92,223 |
| Brooklyn | 201 | 50 | 7 | 258 | 170,013 |
| Manhattan | 170 | 38 | 25 | 233 | 67,133 |
| Queens | 194 | 59 | 4 | 257 | 126,361 |
| Staten Island | 46 | 17 | 2 | 65 | 26,418 |

## Sensitivity Analysis

Two scenarios are used to examine the potential impact of missing
changing station information.

- Confirmed availability = Yes / Children under five × 1,000
- Maximum availability = (Yes + Unknown) / Children under five × 1,000

Both measures represent the number of public restroom facilities
with changing stations per 1,000 children under five.

| Borough | Confirmed | Maximum | Rank Change |
|---|---:|---:|---:|
| Manhattan | 2.53 | 2.90 | 0 |
| Staten Island | 1.74 | 1.82 | 0 |
| Queens | 1.54 | 1.57 | 0 |
| Bronx | 1.43 | 1.45 | 0 |
| Brooklyn | 1.18 | 1.22 | 0 |

Manhattan has the highest confirmed availability per 1,000 children,
while Brooklyn has the lowest. Although Brooklyn has the highest
percentage of operational restrooms with confirmed changing stations,
it also has the largest population of children under five.

The borough rankings remain unchanged under both scenarios.

## Limitations

The data measure the number of facilities with changing stations.
The actual number of changing stations at each facility is unknown.

The analysis also does not account for opening hours, travel distance,
visitors or differences in access to gender-specific restrooms.

The population estimates and restroom records cover different time
periods. These results provide a descriptive comparison of availability.

## Package Functions

| Function | Description |
|---|---|
| fetch_restrooms() | Collect NYC public restroom data |
| fetch_population() | Collect Census population data |
| clean_restrooms() | Clean and classify restroom records |
| clean_population() | Calculate population under five |
| summarize_by_borough() | Summarize restroom counts by borough |
| calculate_availability() | Calculate availability and rankings |
| load_data() | Load an included dataset |

## Testing

Run the tests from the project directory:

```bash
uv run --no-editable pytest -v
```

The tests use sample data and mocked API responses and can run
without an internet connection or API key once dependencies are installed.

## Vignette

See `vignette.ipynb` for an example of how to use the package,
reproduce the analysis and visualize the results.

## License

The original Python code is distributed under the MIT License.
See the LICENSE file for details.

The datasets are provided by NYC Open Data and the U.S. Census Bureau and remain subject to their respective terms of use.