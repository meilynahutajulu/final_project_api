class AirportService:
    def __init__(self, client):
        self.client = client

    def list_airports(self, params=None):
        return self.client.get("/airports", params=params)

    def get_airport(self, airport_id):
        return self.client.get(f"/airports/{airport_id}")

    def calculate_distance(self, origin, destination):
        return self.client.post("/airports/distance", data={"from": origin, "to": destination})
