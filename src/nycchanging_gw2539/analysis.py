import pandas as pd


def summarize_by_borough(operational):
    """Summarize changing station availability by borough.

    Restrooms with missing borough information are excluded.

    Parameters
    ----------
    operational : pandas.DataFrame
        Cleaned restroom data returned by clean_restrooms().

    Returns
    -------
    pandas.DataFrame
        Counts of Yes, No, Unknown and total operational restrooms
        for each borough.
    """
    with_borough = operational.dropna(subset=["borough"])

    station_counts = pd.crosstab(with_borough["borough"], with_borough["station_status"])

    station_counts = station_counts.reindex(columns=["Yes", "No", "Unknown"], fill_value=0)
    station_counts["Total"] = station_counts.sum(axis=1)

    return station_counts.reset_index()
def calculate_availability(station_counts, children):
    """Calculate changing station availability and compare two scenarios.

    The confirmed scenario includes only restrooms known to have
    changing stations. The maximum scenario assumes all restrooms
    with unknown status also have changing stations.

    Parameters
    ----------
    station_counts : pandas.DataFrame
        Borough-level restroom counts.
    children : pandas.DataFrame
        Population estimates for children under five by borough.

    Returns
    -------
    pandas.DataFrame
        Borough-level percentages, availability per 1,000 children,
        rankings and rank changes.

    Raises
    ------
    ValueError
        If population data are missing or non-positive.
    """
    results = station_counts.merge(children, on="borough", how="left", validate="one_to_one")

    if results["under_5"].isna().any() or (results["under_5"] <= 0).any():
        raise ValueError("Missing or invalid population data.")

    results["station_pct"] = results["Yes"] / results["Total"] * 100
    results["unknown_pct"] = results["Unknown"] / results["Total"] * 100

    confirmed = results["Yes"]
    maximum = results["Yes"] + results["Unknown"]
    population = results["under_5"]

    results["confirmed_per_1000"] = confirmed / population * 1000
    results["maximum_per_1000"] = maximum / population * 1000

    results["confirmed_rank"] = results["confirmed_per_1000"].rank(ascending=False, method="min").astype(int)
    results["maximum_rank"] = results["maximum_per_1000"].rank(ascending=False, method="min").astype(int)

    results["rank_change"] = results["confirmed_rank"] - results["maximum_rank"]

    return results
