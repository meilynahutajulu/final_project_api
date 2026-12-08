# Airport Gap API Automation

API automation testing project using **Python, Pytest, Requests, and Allure Report**. This project tests Airport Gap API endpoints using an API Client and Service Layer architecture.

## Tech Stack

- Python
- Pytest
- Requests
- Allure Report
- python-dotenv

## Project Structure

```text
final_project_api/
├── clients/
│   └── api_client.py
├── config/
│   └── settings.py
├── services/
│   ├── airport_service.py
│   ├── favorite_service.py
│   └── token_service.py
├── test_data/
│   └── airport_data.py
├── tests/
│   ├── test_airports.py
│   ├── test_distance.py
│   ├── test_favorites.py
│   └── test_tokens.py
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup (Windows CMD)

1. Clone the repository:

```bash
git clone <repository-url>
cd final_project_api
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create the environment file:

```bash
copy .env.example .env
```

5. Configure the following credentials in `.env`:

```text
AIRPORT_GAP_EMAIL=your_email
AIRPORT_GAP_PASSWORD=your_password
```

Authenticated tests require valid Airport Gap account credentials. Tests requiring authentication will be skipped if credentials are not configured.

## Running Tests

Run all tests:

```bash
pytest
```

Run with detailed output:

```bash
pytest -v
```

Generate Allure results:

```bash
pytest --alluredir=allure-results
```

Open the Allure report:

```bash
allure serve allure-results
```

## Test Coverage

- Airports: list airports, retrieve airport details, and pagination validation.
- Airport Distance: calculate distance and validate missing or invalid parameters.
- Authentication: generate tokens with valid and invalid credentials.
- Favorites: list, retrieve, create, update, and delete favorite records, including negative scenarios.

## Test Results

**21 test cases passed** in the latest full test execution.

## Safety

- Favorite test records are cleaned up after execution.
- The `DELETE /favorites/clear_all` endpoint is intentionally excluded to prevent accidental deletion of all favorites in an account.
- Never commit `.env`, API credentials, or authentication tokens.
- `.env` is excluded through `.gitignore`.

## API Documentation

[Airport Gap API Documentation](https://airportgap.com/docs)
