import os
import pandas as pd
import requests


def fetch_restrooms():
    """Fetch public restroom data from NYC Open Data.

    Returns
    -------
    pandas.DataFrame
        Raw public restroom records in New York City.
    """
    url = "https://data.cityofnewyork.us/resource/i7jb-7jku.json"

    response = requests.get(url, params={"$limit": 10000}, timeout=30)
    response.raise_for_status()

    restrooms = pd.DataFrame(response.json())

    return restrooms


def fetch_population():
    """Fetch population estimates for children under five in New York State.

    The data come from the 2020-2024 ACS 5-Year Estimates.
    A Census API key must be stored in the CENSUS_API_KEY environment variable.

    Returns
    -------
    pandas.DataFrame
        County-level population estimates by sex for children under five.

    Raises
    ------
    ValueError
        If the Census API key is missing.
    RuntimeError
        If the Census API request fails.
    """
    census_key = os.getenv("CENSUS_API_KEY")

    if not census_key:
        raise ValueError("Census API key is missing.")

    url = "https://api.census.gov/data/2024/acs/acs5"

    params = {"get": "NAME,B01001_003E,B01001_027E",
              "for": "county:*",
              "in": "state:36",
              "key": census_key.strip()}

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        raise RuntimeError("Census API request failed.") from None

    acs = pd.DataFrame(data[1:], columns=data[0])

    return acs
