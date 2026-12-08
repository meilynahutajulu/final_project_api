import pytest
import allure
from clients.api_client import APIClient
from config.settings import BASE_URL, API_TIMEOUT, API_EMAIL, API_PASSWORD
from services.airport_service import AirportService
from services.token_service import TokenService
from services.favorite_service import FavoriteService

@pytest.fixture
def public_client():
    client = APIClient(BASE_URL, API_TIMEOUT)
    yield client
    client.session.close()

@pytest.fixture
def airport_service(public_client):
    return AirportService(public_client)

@pytest.fixture
def api_token(public_client):
    if not (API_EMAIL and API_PASSWORD):
        pytest.skip("Set AIRPORT_GAP_EMAIL and AIRPORT_GAP_PASSWORD in .env for authenticated tests.")
    response = TokenService(public_client).create_token(API_EMAIL, API_PASSWORD)
    assert response.status_code == 200, f"Token generation failed: {response.text}"
    token = response.json().get("token")
    assert token, "Token response does not contain 'token'."
    return token

@pytest.fixture
def authenticated_client(api_token):
    client = APIClient(BASE_URL, API_TIMEOUT, token=api_token)
    yield client
    client.session.close()

@pytest.fixture
def favorite_service(authenticated_client):
    return FavoriteService(authenticated_client)

@pytest.fixture
def created_favorite(favorite_service):
    response = favorite_service.create_favorite("KIX", "Temporary automated test favorite")
    assert response.status_code == 201, response.text
    favorite_id = response.json()["data"]["id"]
    yield favorite_id
    # Test cleanup: delete only the resource created by this fixture.
    favorite_service.delete_favorite(favorite_id)
