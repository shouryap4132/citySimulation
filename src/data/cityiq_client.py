import requests
import time
import json
from pathlib import Path

class CityIQClient:
    def __init__(self, api_key, secret):
        self.api_key = api_key
        self.secret = secret
        self.token = None
        self.expiry = 0
        self.base_auth_url = "https://auth.aa.cityiq.io/oauth/token"
        self.base_api_url = "https://api.aa.cityiq.io/v2/"

    def _refresh_token(self):
        payload = {
            "grant_type": "client_credentials",
            "client_id": self.api_key,
            "client_secret": self.secret
        }
        r = requests.post(self.base_auth_url, data=payload)
        r.raise_for_status()
        data = r.json()
        self.token = data["access_token"]
        self.expiry = time.time() + data["expires_in"]

    def _get_headers(self):
        if self.token is None or time.time() > self.expiry:
            self._refresh_token()
        return {"Authorization": f"Bearer {self.token}"}

    def get_assets(self):
        url = self.base_api_url + "assets"
        r = requests.get(url, headers=self._get_headers())
        r.raise_for_status()
        return r.json()

    def save_assets(self, path="data/cityiq/sensors.json"):
        assets = self.get_assets()
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(assets, indent=2))
        print(f"Saved {len(assets.get('assets',[]))} assets to {path}")
        return assets
