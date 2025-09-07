import requests

BASE_URL = "https://drupal-ai-assistant.ddev.site"

class APIClient:
    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")

    def post(self, url: str, params: dict = None):
        full_url = f"{self.base_url}/{url.lstrip('/')}"
        response = requests.post(full_url, params=params, verify=False)
        return response.json()