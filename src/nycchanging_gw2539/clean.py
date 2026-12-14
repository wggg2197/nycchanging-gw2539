import pandas as pd


def clean_restrooms(restrooms):
    """Clean NYC public restroom data.

    Keep operational restrooms, identify boroughs and classify
    changing station availability as Yes, No or Unknown.

    Parameters
    ----------
    restrooms : pandas.DataFrame
        Raw restroom data returned by fetch_restrooms().

    Returns
    -------
    pandas.DataFrame
        Operational restroom records with borough and station status.
    """
    operational = restrooms[restrooms["status"].eq("Operational")].copy()

    borough_names = {1: "Staten Island",
                     2: "Brooklyn",
                     3: "Queens",
                     4: "Manhattan",
                     5: "Bronx"}

    borough_col = ":@computed_region_yeji_bk3q"
    borough_codes = pd.to_numeric(operational[borough_col], errors="coerce")
    operational["borough"] = borough_codes.map(borough_names)

    station = operational["changing_stations"].astype("string")
    station = station.str.strip().str.strip('"').str.lower()

    has_station = station.eq("yes") | station.str.startswith("yes,")

    operational["station_status"] = "Unknown"
    operational.loc[has_station.fillna(False), "station_status"] = "Yes"
    operational.loc[station.eq("no").fillna(False), "station_status"] = "No"

    return operational
def clean_population(acs):
    """Calculate the population under five for each NYC borough.

    Parameters
    ----------
    acs : pandas.DataFrame
        Raw Census data returned by fetch_population().

    Returns
    -------
    pandas.DataFrame
        Five NYC boroughs and their estimated populations under five.
    """
    acs = acs.copy()

    county_to_borough = {"36005": "Bronx",
                         "36047": "Brooklyn",
                         "36061": "Manhattan",
                         "36081": "Queens",
                         "36085": "Staten Island"}

    acs["fips"] = acs["state"] + acs["county"]
    acs["borough"] = acs["fips"].map(county_to_borough)

    children = acs[acs["borough"].notna()].copy()

    boys = pd.to_numeric(children["B01001_003E"])
    girls = pd.to_numeric(children["B01001_027E"])

    children["under_5"] = boys + girls
    children = children[["borough", "under_5"]].reset_index(drop=True)

    return children
