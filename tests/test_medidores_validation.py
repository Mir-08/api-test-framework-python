import pytest
import jsonschema
from utils.api_client import APIClient


class TestMedidoresValidation:
    """Data structure and schema validation"""
    
    ENDPOINT = "/posts"
    
    def test_response_matches_expected_schema(self, api_client: APIClient, schemas: dict):
        """Response should match expected JSON schema"""
        response = api_client.get_by_id(self.ENDPOINT, 1)
        
        assert response.status_code == 200
        jsonschema.validate(instance=response.json(), schema=schemas["medidor_schema"])
    
    def test_all_medidores_have_required_fields(self, api_client: APIClient, schemas: dict):
        """Every medidor in list should have required fields"""
        response = api_client.get(self.ENDPOINT)
        
        assert response.status_code == 200
        medidores = response.json()
        
        for medidor in medidores[:10]:  # Check first 10
            jsonschema.validate(instance=medidor, schema=schemas["medidor_schema"])
    
    def test_medidor_id_is_positive_integer(self, api_client: APIClient):
        """Medidor ID should be a positive integer"""
        response = api_client.get_by_id(self.ENDPOINT, 1)
        
        assert response.status_code == 200
        assert isinstance(response.json()["id"], int)
        assert response.json()["id"] > 0
    
    def test_user_id_is_valid(self, api_client: APIClient):
        """User ID should be within expected range"""
        response = api_client.get_by_id(self.ENDPOINT, 1)
        
        assert response.status_code == 200
        user_id = response.json()["userId"]
        assert isinstance(user_id, int)
        assert 1 <= user_id <= 10  # jsonplaceholder uses 1-10
    
    def test_title_and_body_are_strings(self, api_client: APIClient):
        """Title and body fields should be strings"""
        response = api_client.get_by_id(self.ENDPOINT, 1)
        
        assert response.status_code == 200
        assert isinstance(response.json()["title"], str)
        assert isinstance(response.json()["body"], str)
    
    def test_response_has_no_null_values(self, api_client: APIClient):
        """Response should not contain null values for required fields"""
        response = api_client.get_by_id(self.ENDPOINT, 1)
        
        assert response.status_code == 200
        data = response.json()
        for key, value in data.items():
            assert value is not None, f"Field {key} is null"