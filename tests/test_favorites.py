import pytest
import allure
from test_data.airport_data import INVALID_FAVORITE_ID, FAVORITE_NOTE, UPDATED_FAVORITE_NOTE

@allure.epic("Airport Gap API")
@allure.feature("Favorites")
class TestFavorites:
    @pytest.mark.positive
    @allure.story("List favorites with authentication")
    def test_list_favorites(self, favorite_service):
        response = favorite_service.list_favorites()
        assert response.status_code == 200
        assert isinstance(response.json().get("data"), list)

    @pytest.mark.negative
    @allure.story("List favorites without authentication")
    def test_list_favorites_unauthorized(self, public_client):
        response = public_client.get("/favorites")
        assert response.status_code == 401

    @pytest.mark.positive
    @allure.story("Get favorite by ID")
    def test_get_favorite(self, favorite_service, created_favorite):
        response = favorite_service.get_favorite(created_favorite)
        assert response.status_code == 200
        assert response.json()["data"]["id"] == str(created_favorite)

    @pytest.mark.negative
    @allure.story("Get unknown favorite ID")
    def test_get_favorite_not_found(self, favorite_service):
        response = favorite_service.get_favorite(INVALID_FAVORITE_ID)
        assert response.status_code in (404, 422)

    @pytest.mark.positive
    @allure.story("Create favorite airport")
    def test_create_favorite(self, favorite_service):
        response = favorite_service.create_favorite("KIX", FAVORITE_NOTE)
        assert response.status_code == 201
        favorite_id = response.json()["data"]["id"]
        assert response.json()["data"]["attributes"]["note"] == FAVORITE_NOTE
        # Explicit cleanup of this test-created record.
        cleanup = favorite_service.delete_favorite(favorite_id)
        assert cleanup.status_code == 204

    @pytest.mark.negative
    @allure.story("Create favorite with invalid airport")
    def test_create_favorite_invalid_airport(self, favorite_service):
        response = favorite_service.create_favorite("INVALID_AIRPORT_CODE", "negative test")
        assert response.status_code in (404, 422)

    @pytest.mark.positive
    @allure.story("Update favorite note")
    def test_update_favorite(self, favorite_service, created_favorite):
        response = favorite_service.update_favorite(created_favorite, UPDATED_FAVORITE_NOTE)
        assert response.status_code == 200
        assert response.json()["data"]["attributes"]["note"] == UPDATED_FAVORITE_NOTE

    @pytest.mark.negative
    @allure.story("Update unknown favorite")
    def test_update_favorite_not_found(self, favorite_service):
        response = favorite_service.update_favorite(INVALID_FAVORITE_ID, "should not update")
        assert response.status_code in (404, 422)

    @pytest.mark.positive
    @allure.story("Delete favorite")
    def test_delete_favorite(self, favorite_service):
        create_response = favorite_service.create_favorite("KIX", "Delete test fixture")
        assert create_response.status_code == 201
        favorite_id = create_response.json()["data"]["id"]
        delete_response = favorite_service.delete_favorite(favorite_id)
        assert delete_response.status_code == 204
        get_response = favorite_service.get_favorite(favorite_id)
        assert get_response.status_code == 404

    @pytest.mark.negative
    @allure.story("Delete unknown favorite")
    def test_delete_favorite_not_found(self, favorite_service):
        response = favorite_service.delete_favorite(INVALID_FAVORITE_ID)
        assert response.status_code in (404, 422)

    @pytest.mark.negative
    @allure.story("Clear all favorites without authentication")
    def test_clear_all_unauthorized(self, public_client):
        response = public_client.delete("/favorites/clear_all")
        assert response.status_code == 401
