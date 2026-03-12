from app.service import transform_country_data


def test_transform_country_data_returns_clean_profile():
    raw_country = {
        "name": {"common": "Nigeria"},
        "capital": ["Abuja"],
        "region": "Africa",
        "subregion": "Western Africa",
        "population": 223804632,
        "currencies": {
            "NGN": {"name": "Nigerian naira", "symbol": "₦"}
        },
        "languages": {
            "eng": "English"
        },
        "timezones": ["UTC+01:00"],
        "flags": {
            "png": "https://flagcdn.com/w320/ng.png"
        },
        "borders": ["BEN", "CMR", "TCD", "NER"],
    }

    result = transform_country_data(raw_country)

    assert result == {
        "name": "Nigeria",
        "capital": "Abuja",
        "region": "Africa",
        "subregion": "Western Africa",
        "population": 223804632,
        "population_bucket": "high",
        "currencies": ["Nigerian naira"],
        "languages": ["English"],
        "timezones": ["UTC+01:00"],
        "flag_url": "https://flagcdn.com/w320/ng.png",
        "borders_count": 4,
    }


def test_transform_country_data_handles_missing_optional_fields():
    raw_country = {
        "name": {"common": "Atlantis"},
        "region": "Unknown",
        "population": 50000,
    }

    result = transform_country_data(raw_country)

    assert result == {
        "name": "Atlantis",
        "capital": None,
        "region": "Unknown",
        "subregion": None,
        "population": 50000,
        "population_bucket": "low",
        "currencies": [],
        "languages": [],
        "timezones": [],
        "flag_url": None,
        "borders_count": 0,
    }


def test_population_bucket_low():
    raw_country = {
        "name": {"common": "Smallland"},
        "region": "Test",
        "population": 900000,
    }

    result = transform_country_data(raw_country)

    assert result["population_bucket"] == "low"


def test_population_bucket_medium():
    raw_country = {
        "name": {"common": "Midland"},
        "region": "Test",
        "population": 12000000,
    }

    result = transform_country_data(raw_country)

    assert result["population_bucket"] == "medium"


def test_population_bucket_high():
    raw_country = {
        "name": {"common": "Bigland"},
        "region": "Test",
        "population": 150000000,
    }

    result = transform_country_data(raw_country)

    assert result["population_bucket"] == "high"