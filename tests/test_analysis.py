import pandas as pd
import pytest
from nycchanging_gw2539 import summarize_by_borough, calculate_availability


def test_summarize_by_borough():
    data = pd.DataFrame({
        "borough": ["Brooklyn", "Brooklyn", "Brooklyn", "Queens", None],
        "station_status": ["Yes", "No", "Unknown", "Yes", "Yes"]})

    result = summarize_by_borough(data)

    assert len(result) == 2
    assert result["Total"].sum() == 4
    assert result["Yes"].tolist() == [1, 1]
    assert result["No"].tolist() == [1, 0]
    assert result["Unknown"].tolist() == [1, 0]


def test_calculate_availability():
    counts = pd.DataFrame({
        "borough": ["Brooklyn", "Queens"],
        "Yes": [10, 20],
        "No": [5, 8],
        "Unknown": [5, 2],
        "Total": [20, 30]})

    children = pd.DataFrame({
        "borough": ["Brooklyn", "Queens"],
        "under_5": [2000, 5000]})

    result = calculate_availability(counts, children)

    assert result.loc[0, "station_pct"] == pytest.approx(50)
    assert result.loc[0, "unknown_pct"] == pytest.approx(25)
    assert result.loc[0, "confirmed_per_1000"] == pytest.approx(5)
    assert result.loc[0, "maximum_per_1000"] == pytest.approx(7.5)
    assert result["confirmed_rank"].tolist() == [1, 2]
    assert result["maximum_rank"].tolist() == [1, 2]


@pytest.mark.parametrize("population", [0, -100, None])
def test_invalid_population(population):
    counts = pd.DataFrame({
        "borough": ["Brooklyn"],
        "Yes": [10],
        "No": [5],
        "Unknown": [5],
        "Total": [20]})

    children = pd.DataFrame({
        "borough": ["Brooklyn"],
        "under_5": [population]})

    with pytest.raises(ValueError):
        calculate_availability(counts, children)
