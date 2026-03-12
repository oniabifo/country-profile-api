# Country Profile API

A small FastAPI microservice that fetches country data from the REST Countries API and returns a cleaned, normalized country profile.

This project was built as a technical evaluation with a focus on:

- test-driven development
- clean API design
- maintainable code structure
- practical containerized setup with Docker and Docker Compose

## Overview

The API accepts a country name and returns a simplified country profile instead of exposing the raw upstream response directly.

It normalizes the response into a cleaner contract and derives an additional field, `population_bucket`, to demonstrate application-specific logic beyond simple passthrough behavior.

### Example

`GET /countries/nigeria`

```json
{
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
  "borders_count": 4
}

Endpoints
GET /health

Returns a simple health response.

Example response:

{
  "status": "ok"
}