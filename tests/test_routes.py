from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_country_returns_profile(mocker):
    mocker.patch(
        "app.main.client.get_country_by_name",
        return_value={
            "name": {"common": "Nigeria"},
            "capital": ["Abuja"],
            "region": "Africa",
            "subregion": "Western Africa",
            "population": 223804632,
            "currencies": {"NGN": {"name": "Nigerian naira", "symbol": "₦"}},
            "languages": {"eng": "English"},
            "timezones": ["UTC+01:00"],
            "flags": {"png": "https://flagcdn.com/w320/ng.png"},
            "borders": ["BEN", "CMR", "TCD", "NER"],
        },
    )

    response = client.get("/countries/nigeria")

    assert response.status_code == 200
    assert response.json()["name"] == "Nigeria"
    assert response.json()["population_bucket"] == "high"


def test_get_country_returns_404_when_not_found(mocker):
    from app.exceptions import CountryNotFoundError

    mocker.patch(
        "app.main.client.get_country_by_name",
        side_effect=CountryNotFoundError("Country 'wakanda' not found"),
    )

    response = client.get("/countries/wakanda")

    assert response.status_code == 404
    assert response.json() == {"detail": "Country 'wakanda' not found"}


def test_get_country_returns_502_on_upstream_error(mocker):
    from app.exceptions import UpstreamServiceError

    mocker.patch(
        "app.main.client.get_country_by_name",
        side_effect=UpstreamServiceError("Failed to reach REST Countries"),
    )

    response = client.get("/countries/nigeria")

    assert response.status_code == 502
    assert response.json() == {"detail": "Failed to reach REST Countries"}