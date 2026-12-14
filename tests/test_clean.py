import pandas as pd
from nycchanging_gw2539 import clean_restrooms, clean_population


def test_clean_restrooms():
    data = pd.DataFrame({
        "status": ["Operational", "Operational", "Operational", "Not Operational"],
        "changing_stations": ["Yes", "No", None, "Yes"],
        ":@computed_region_yeji_bk3q": ["2", "3", "4", "5"]})

    result = clean_restrooms(data)

    assert len(result) == 3
    assert result["borough"].tolist() == ["Brooklyn", "Queens", "Manhattan"]
    assert result["station_status"].tolist() == ["Yes", "No", "Unknown"]


def test_changing_station_categories():
    data = pd.DataFrame({
        "status": ["Operational", "Operational"],
        "changing_stations": ["Yes, in women's restroom only", "Yes, in men's restroom only"],
        ":@computed_region_yeji_bk3q": ["1", "5"]})

    result = clean_restrooms(data)

    assert result["station_status"].tolist() == ["Yes", "Yes"]


def test_clean_population():
    data = pd.DataFrame({
        "state": ["36", "36", "36"],
        "county": ["005", "047", "001"],
        "B01001_003E": ["100", "200", "300"],
        "B01001_027E": ["150", "250", "350"]})

    result = clean_population(data)

    assert len(result) == 2
    assert result["borough"].tolist() == ["Bronx", "Brooklyn"]
    assert result["under_5"].tolist() == [250, 450]
