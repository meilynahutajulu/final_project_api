class TokenService:
    def __init__(self, client):
        self.client = client

    def create_token(self, email, password):
        return self.client.post("/tokens", data={"email": email, "password": password})
