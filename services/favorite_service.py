class FavoriteService:
    def __init__(self, client):
        self.client = client

    def list_favorites(self):
        return self.client.get("/favorites")

    def get_favorite(self, favorite_id):
        return self.client.get(f"/favorites/{favorite_id}")

    def create_favorite(self, airport_id, note=None):
        payload = {"airport_id": airport_id}
        if note is not None:
            payload["note"] = note
        return self.client.post("/favorites", data=payload)

    def update_favorite(self, favorite_id, note):
        return self.client.patch(f"/favorites/{favorite_id}", data={"note": note})

    def delete_favorite(self, favorite_id):
        return self.client.delete(f"/favorites/{favorite_id}")

    def clear_all(self):
        return self.client.delete("/favorites/clear_all")
