import pytest
import yaml
import json
from utils.api_client import APIClient
from utils.data_generator import DataGenerator


@pytest.fixture(scope="session")
def config():
    """Load configuration once per test session"""
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)


@pytest.fixture(scope="session")
def test_data():
    """Load test data once per session"""
    with open("data/test_data.json", "r") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def schemas():
    """Load expected schemas once per session"""
    with open("data/expected_schemas.json", "r") as file:
        return json.load(file)


@pytest.fixture
def api_client():
    """Create new API client for each test"""
    return APIClient()


@pytest.fixture
def data_generator():
    """Create data generator instance"""
    return DataGenerator()


@pytest.fixture
def valid_medidor_id():
    """Valid medidor ID for testing"""
    return 1


@pytest.fixture
def nonexistent_id():
    """Non-existent ID for error testing"""
    return 99999


@pytest.fixture(params=[0, -1, 99999, 100000])
def invalid_id(request):
    """Parametrized fixture for various invalid IDs"""
    return request.param