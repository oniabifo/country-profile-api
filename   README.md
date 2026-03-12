# Country Profile API

A small FastAPI microservice that fetches country data from the REST Countries API and returns a cleaned, normalized country profile.

This project was built as a technical evaluation with a focus on:

- test-driven development
- clean API design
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
```

## Endpoints

### `GET /health`

Returns a simple health response.

Example response:

```json
{
  "status": "ok"
}
```

### `GET /countries/{name}`

Returns a normalized country profile for the requested country.

## Tech Stack

- Python 3.11
- FastAPI
- pytest
- httpx
- Docker
- Docker Compose

## Why I Chose This Project

I wanted a project that was small enough to complete within the time expectation, but still realistic enough to demonstrate TDD, API design, error handling, and clean code structure.

Using REST Countries as the upstream data source kept the app simple and fast to build, while still giving me room to shape the response into an application-specific project.

## TDD Approach

I followed a test-first workflow, starting with the service layer where the core transformation logic lives.

The sequence was:

1. write failing unit tests for transforming raw country data
2. implement the minimum code needed to make those tests pass
3. refactor the transformation logic for readability
4. add the API routes
5. write route-level tests for successful and failure scenarios
6. mock the external client to keep tests deterministic

I started with the service layer because it contains the core business logic and is the fastest part of the system to test and evolve.

## AI Usage

I used AI primarily to support the TDD workflow.

It helped me:

- think through test cases before implementation
- identify edge cases worth covering
- iterate on small implementation details after defining expected behavior in tests


## Project Structure
```text
country-profile-api/
  app/
    __init__.py
    exceptions.py
    main.py
    restcountries_client.py
    schemas.py
    service.py
  tests/
    test_health.py
    test_routes.py
    test_service.py
  compose.yaml
  Dockerfile
  pytest.ini
  requirements.txt
  README.md
```

## Running Locally

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app.main:app --reload
```

The app will be available at:

- `http://localhost:8000`
- `http://localhost:8000/docs`

## Running with Docker

Build the image:

```bash
docker build -t country-profile-api .
```

Run the container:

```bash
docker run --rm -p 8000:8000 country-profile-api
```

## Running with Docker Compose

Start the application:

```bash
docker compose up --build
```

If your compose setup exposes the API service on port 8000, it will be available at:

- `http://localhost:8000`
- `http://localhost:8000/docs`

## Running Tests

Run tests locally:

```bash
pytest -v
```

If you want to run tests in containers, use your compose test service if configured, for example:

```bash
docker compose run --rm tests
```

## Test Strategy

This project uses a layered test strategy.

### Unit Tests

Unit tests focus on the transformation logic in `service.py`, including:

- normalized field extraction
- handling missing optional data
- deriving `population_bucket`

### Route Tests

Route tests focus on the FastAPI layer, including:

- successful country lookup
- not found responses
- upstream failure responses
- health check behavior

To keep the test suite stable and deterministic, the external REST Countries client is mocked in route tests.

## Tradeoffs

I intentionally kept the project small and focused.

Included:

- normalized response contract
- service-layer logic
- route-level error handling
- unit and API tests
- Docker and Docker Compose setup

These choices were deliberate so the project could stay centered on TDD, clarity, and correctness.

## Notes

The application depends on the public REST Countries API as an upstream data source. The route-level tests do not rely on live upstream calls, since the client is mocked to keep the test suite fast and reliable.

## Author

Abifoluwa Oni