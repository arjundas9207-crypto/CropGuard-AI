#backend/services/satellite.py
import requests
from datetime import datetime, timedelta

class SentinelHubService:
    BASE_URL = "https://services.sentinel-hub.com"
    TOKEN_URL = "https://services.sentinel-hub.com/oauth/token"

    def __init__(self, client_id: str, client_secret: str):
        self.client_id, self.client_secret = client_id, client_secret
        self._token, self._token_expiry = None, None

    def _get_token(self) -> str:
        if self._token and datetime.utcnow() < self._token_expiry:
            return self._token
        r = requests.post(self.TOKEN_URL, data={
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret})
        d = r.json()
        self._token = d["access_token"]
        self._token_expiry = datetime.utcnow() + timedelta(seconds=d["expires_in"] - 60)
        return self._token

    def fetch_ndvi(self, bbox: list, start: str, end: str) -> bytes:
        headers = {
            "Authorization": f"Bearer {self._get_token()}",
            "Content-Type": "application/json"
        }
        payload = {
            "input": {
                "bounds": {"bbox": bbox},
                "data": [{
                    "type": "sentinel-2-l2a",
                    "dataFilter": {
                        "timeRange": {"from": start, "to": end},
                        "maxCloudCoverage": 20
                    }
                }]
            },
            "evalscript": "EVALSCRIPT_NDVI",  # Note: Requires evalscripts/ndvi.js implementation later
            "output": {
                "resx": 10, "resy": 10,
                "responses": [{"format": {"type": "image/tiff"}}]
            }
        }
        r = requests.post(f"{self.BASE_URL}/api/v1/process", json=payload, headers=headers)
        r.raise_for_status()
        return r.content  # GeoTIFF bytes

    def get_available_dates(self, bbox, start, end) -> list:
        headers = {
            "Authorization": f"Bearer {self._get_token()}",
            "Content-Type": "application/json"
        }
        r = requests.post(
            f"{self.BASE_URL}/api/v1/catalog/1.0.0/search",
            json={
                "collections": ["sentinel-2-l2a"],
                "datetime": f"{start}/{end}",
                "bbox": bbox,
                "limit": 50,
                "filter": "eo:cloud_cover<20"
            },
            headers=headers
        )
        return sorted({f["properties"]["datetime"][:10] for f in r.json().get("features", [])})

sentinel = SentinelHubService(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET"
)