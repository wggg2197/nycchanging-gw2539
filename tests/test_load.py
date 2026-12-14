import pandas as pd
import pytest
from nycchanging_gw2539 import load_data


@pytest.mark.parametrize("name", ["restrooms", "population", "availability"])
def test_load_data(name):
    data = load_data(name)

    assert isinstance(data, pd.DataFrame)
    assert not data.empty
    assert "borough" in data.columns


def test_population_data():
    data = load_data("population")

    assert len(data) == 5
    assert data["borough"].nunique() == 5
    assert (data["under_5"] > 0).all()


def test_availability_data():
    data = load_data("availability")

    assert len(data) == 5
    assert (data["confirmed_per_1000"] <= data["maximum_per_1000"]).all()


def test_invalid_dataset():
    with pytest.raises(ValueError):
        load_data("invalid")
        