import pytest
import allure
from test_data.airport_data import DISTANCE_ORIGIN, DISTANCE_DESTINATION

@allure.epic("Airport Gap API")
@allure.feature("Airport Distance")
class TestAirportDistance:
    @pytest.mark.positive
    @allure.story("Calculate distance between valid airports")
    def test_calculate_distance(self, airport_service):
        response = airport_service.calculate_distance(DISTANCE_ORIGIN, DISTANCE_DESTINATION)
        assert response.status_code == 200
        attributes = response.json()["data"]["attributes"]
        assert attributes["from_airport"]["iata"] == DISTANCE_ORIGIN
        assert attributes["to_airport"]["iata"] == DISTANCE_DESTINATION
        assert attributes["kilometers"] >= 0
        assert attributes["miles"] >= 0

    @pytest.mark.negative
    @allure.story("Calculate distance with missing destination")
    def test_distance_missing_parameter(self, public_client):
        response = public_client.post("/airports/distance", data={"from": DISTANCE_ORIGIN})
        assert response.status_code in (400, 422)

    @pytest.mark.negative
    @allure.story("Calculate distance with invalid airport code")
    def test_distance_invalid_airport(self, airport_service):
        response = airport_service.calculate_distance("INVALID", DISTANCE_DESTINATION)
        assert response.status_code in (404, 422)
