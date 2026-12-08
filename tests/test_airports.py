import pytest
import allure
from test_data.airport_data import VALID_AIRPORT_ID, INVALID_AIRPORT_ID

@allure.epic("Airport Gap API")
@allure.feature("Airports")
class TestAirports:
    @pytest.mark.positive
    @allure.story("List airports")
    def test_get_airports(self, airport_service):
        response = airport_service.list_airports()
        assert response.status_code == 200
        body = response.json()
        assert isinstance(body.get("data"), list)
        assert len(body["data"]) > 0
        assert "links" in body

    @pytest.mark.negative
    @allure.story("List airports with invalid pagination")
    def test_get_airports_invalid_page(self, airport_service):
        response = airport_service.list_airports(params={"page": "not-a-number"})

        assert response.status_code == 404
        assert response.json()["error"] == "Not Found"

    @pytest.mark.positive
    @allure.story("Get airport by valid IATA code")
    def test_get_airport_by_id(self, airport_service):
        response = airport_service.get_airport(VALID_AIRPORT_ID)
        assert response.status_code == 200
        assert response.json()["data"]["id"] == VALID_AIRPORT_ID

    @pytest.mark.negative
    @allure.story("Get airport with unknown IATA code")
    def test_get_airport_unknown_id(self, airport_service):
        response = airport_service.get_airport(INVALID_AIRPORT_ID)
        assert response.status_code == 404
