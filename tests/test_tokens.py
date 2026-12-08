import pytest
import allure
from config.settings import API_EMAIL, API_PASSWORD
from services.token_service import TokenService

@allure.epic("Airport Gap API")
@allure.feature("Authentication")
class TestTokens:
    @pytest.mark.positive
    @allure.story("Generate token with valid account")
    def test_create_token_valid_credentials(self, public_client):
        if not (API_EMAIL and API_PASSWORD):
            pytest.skip("Set AIRPORT_GAP_EMAIL and AIRPORT_GAP_PASSWORD in .env.")
        response = TokenService(public_client).create_token(API_EMAIL, API_PASSWORD)
        assert response.status_code == 200
        assert response.json().get("token")

    @pytest.mark.negative
    @allure.story("Generate token with invalid credentials")
    def test_create_token_invalid_credentials(self, public_client):
        response = TokenService(public_client).create_token("invalid-user@example.com", "wrong-password")
        assert response.status_code == 401

    @pytest.mark.negative
    @allure.story("Generate token with missing password")
    def test_create_token_missing_password(self, public_client):
        response = public_client.post("/tokens", data={"email": "qa@example.com"})
        assert response.status_code in (400, 401, 422)
