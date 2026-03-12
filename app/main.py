from fastapi import FastAPI, HTTPException

from app.exceptions import CountryNotFoundError, UpstreamServiceError
from app.restcountries_client import RestCountriesClient
from app.schemas import CountryProfile
from app.service import transform_country_data

app = FastAPI(title="Country Profile API")
client = RestCountriesClient()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/countries/{name}", response_model=CountryProfile)
def get_country(name: str):
    try:
        raw_country = client.get_country_by_name(name)
        return transform_country_data(raw_country)
    except CountryNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except UpstreamServiceError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc