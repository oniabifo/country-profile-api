def get_population_bucket(population: int) -> str:
    if population < 1_000_000:
        return "low"
    if population < 50_000_000:
        return "medium"
    return "high"


def transform_country_data(raw_country: dict) -> dict:
    capital_list = raw_country.get("capital") or []
    currencies = raw_country.get("currencies") or {}
    languages = raw_country.get("languages") or {}
    timezones = raw_country.get("timezones") or []
    flags = raw_country.get("flags") or {}
    borders = raw_country.get("borders") or []

    population = raw_country.get("population", 0)

    return {
        "name": raw_country.get("name", {}).get("common"),
        "capital": capital_list[0] if capital_list else None,
        "region": raw_country.get("region"),
        "subregion": raw_country.get("subregion"),
        "population": population,
        "population_bucket": get_population_bucket(population),
        "currencies": [value["name"] for value in currencies.values()],
        "languages": list(languages.values()),
        "timezones": timezones,
        "flag_url": flags.get("png"),
        "borders_count": len(borders),
    }