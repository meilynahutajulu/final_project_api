import requests
import allure

class APIClient:
    def __init__(self, base_url: str, timeout: int = 20, token: str | None = None):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})
        if token:
            self.set_token(token)

    def set_token(self, token: str):
        # Airport Gap docs accept Bearer token=<token>; this format is used consistently.
        self.session.headers.update({"Authorization": f"Bearer token={token}"})

    def request(self, method: str, path: str, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}"
        with allure.step(f"{method.upper()} {url}"):
            response = self.session.request(method, url, timeout=self.timeout, **kwargs)
            allure.attach(response.text[:10000], name="response-body",
                          attachment_type=allure.attachment_type.TEXT)
            return response

    def get(self, path, **kwargs): return self.request("GET", path, **kwargs)
    def post(self, path, **kwargs): return self.request("POST", path, **kwargs)
    def patch(self, path, **kwargs): return self.request("PATCH", path, **kwargs)
    def delete(self, path, **kwargs): return self.request("DELETE", path, **kwargs)
