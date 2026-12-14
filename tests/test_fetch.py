import pytest
from unittest.mock import patch
from nycchanging_gw2539 import fetch_restrooms, fetch_population


def test_fetch_restrooms():
    with patch("nycchanging_gw2539.fetch.requests.get") as mock_get:
        mock_get.return_value.json.return_value = [
            {"facility_name": "Test Park", "status": "Operational"}]

        result = fetch_restrooms()

        assert len(result) == 1
        assert result.loc[0, "facility_name"] == "Test Park"


def test_fetch_population(monkeypatch):
    monkeypatch.setenv("CENSUS_API_KEY", "test_key")

    with patch("nycchanging_gw2539.fetch.requests.get") as mock_get:
        mock_get.return_value.json.return_value = [
            ["NAME", "B01001_003E", "B01001_027E", "state", "county"],
            ["Bronx County", "100", "150", "36", "005"]]

        result = fetch_population()

        assert len(result) == 1
        assert result.loc[0, "county"] == "005"
        assert result.loc[0, "B01001_003E"] == "100"


def test_missing_api_key(monkeypatch):
    monkeypatch.delenv("CENSUS_API_KEY", raising=False)

    with pytest.raises(ValueError):
        fetch_population()
        