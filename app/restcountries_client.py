import httpx

from app.exceptions import CountryNotFoundError, UpstreamServiceError


class RestCountriesClient:
    BASE_URL = "https://restcountries.com/v3.1/name"

    def get_country_by_name(self, name: str) -> dict:
        url = f"{self.BASE_URL}/{name}"

        try:
            response = httpx.get(url, timeout=10.0)
        except httpx.HTTPError as exc:
            raise UpstreamServiceError("Failed to reach REST Countries") from exc

        if response.status_code == 404:
            raise CountryNotFoundError(f"Country '{name}' not found")

        if response.status_code != 200:
            raise UpstreamServiceError("Unexpected response from REST Countries")

        data = response.json()

        if not data:
            raise CountryNotFoundError(f"Country '{name}' not found")

        return data[0]