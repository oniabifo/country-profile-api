from typing import Optional

from pydantic import BaseModel


class CountryProfile(BaseModel):
    name: str
    capital: Optional[str]
    region: str
    subregion: Optional[str]
    population: int
    population_bucket: str
    currencies: list[str]
    languages: list[str]
    timezones: list[str]
    flag_url: Optional[str]
    borders_count: int