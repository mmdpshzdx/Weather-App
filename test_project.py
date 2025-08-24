import pytest
from project import location_key, one_day_forecast, five_days_forecast

def test_location_key():
    assert location_key("baku") == "27103"
    assert location_key("london") == "328328"
    assert location_key("new york") == "349727"

def test_one_day_forecast():
    forecast = one_day_forecast(27103, "C")
    assert isinstance(forecast, str)
    assert "°C" in forecast
    forecast1 = one_day_forecast(328328, "F")
    assert isinstance(forecast1, str)
    assert "°F" in forecast1

def test_five_days_forecast():
    forecast = five_days_forecast(27103, "F")
    assert isinstance(forecast, list)
    for day in forecast:
        assert "°F" in day
    forecast1 = five_days_forecast(349727, "C")
    for day in forecast1:
        assert "°C" in day
    assert isinstance(forecast1, list)
