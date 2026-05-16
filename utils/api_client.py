import requests
import yaml
import logging
from typing import Dict, Any, Optional

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load config
with open("config/config.yaml", "r") as file:
    config = yaml.safe_load(file)

BASE_URL = config["base_url"]
TIMEOUT = config["timeout"]


class APIClient:
    """Reusable API client with all HTTP methods"""
    
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update(config["headers"])
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """GET request"""
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET {url}")
        response = self.session.get(url, params=params, timeout=TIMEOUT)
        logger.info(f"Response: {response.status_code}")
        return response
    
    def get_by_id(self, endpoint: str, item_id: int) -> requests.Response:
        """GET request with ID"""
        return self.get(f"{endpoint}/{item_id}")
    
    def post(self, endpoint: str, data: Optional[Dict] = None) -> requests.Response:
        """POST request"""
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST {url} with data: {data}")
        response = self.session.post(url, json=data, timeout=TIMEOUT)
        logger.info(f"Response: {response.status_code}")
        return response
    
    def put(self, endpoint: str, item_id: int, data: Optional[Dict] = None) -> requests.Response:
        """PUT request"""
        url = f"{self.base_url}{endpoint}/{item_id}"
        logger.info(f"PUT {url} with data: {data}")
        response = self.session.put(url, json=data, timeout=TIMEOUT)
        logger.info(f"Response: {response.status_code}")
        return response
    
    def patch(self, endpoint: str, item_id: int, data: Optional[Dict] = None) -> requests.Response:
        """PATCH request (partial update)"""
        url = f"{self.base_url}{endpoint}/{item_id}"
        logger.info(f"PATCH {url} with data: {data}")
        response = self.session.patch(url, json=data, timeout=TIMEOUT)
        logger.info(f"Response: {response.status_code}")
        return response
    
    def delete(self, endpoint: str, item_id: int) -> requests.Response:
        """DELETE request"""
        url = f"{self.base_url}{endpoint}/{item_id}"
        logger.info(f"DELETE {url}")
        response = self.session.delete(url, timeout=TIMEOUT)
        logger.info(f"Response: {response.status_code}")
        return response