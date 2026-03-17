import requests
from requests import Response
from config.endpoints import BASE_URL


class BaseClient:
    def __init__(self, base_url: str = BASE_URL, token: str | None = None):
        self.base_url = base_url
        self.token = token

    @property
    def headers(self):
        if self.token:
            return {"Authorization": self.token}
        return {}

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def request(self, method: str, path: str, data: dict | None = None) -> Response:
        return requests.request(
            method=method,
            url=self._url(path),
            json=data,
            headers=self.headers,
        )

    def get(self, path: str) -> Response:
        return self.request("GET", path)

    def post(self, path: str, data: dict) -> Response:
        return self.request("POST", path, data)

    def patch(self, path: str, data: dict) -> Response:
        return self.request("PATCH", path, data)

    def delete(self, path: str) -> Response:
        return self.request("DELETE", path)
