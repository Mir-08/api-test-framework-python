import pytest
from utils.api_client import APIClient
from utils.data_generator import DataGenerator


class TestMedidoresCRUD:
    """Complete CRUD operations testing"""
    
    ENDPOINT = "/posts"
    
    def test_get_all_medidores_returns_list(self, api_client: APIClient):
        """GET /medidores - should return a list"""
        response = api_client.get(self.ENDPOINT)
        
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0
    
    def test_get_medidor_by_id_returns_correct_item(self, api_client: APIClient, valid_medidor_id: int):
        """GET /medidores/:id - should return specific medidor"""
        response = api_client.get_by_id(self.ENDPOINT, valid_medidor_id)
        
        assert response.status_code == 200
        assert response.json()["id"] == valid_medidor_id
    
    def test_create_medidor_returns_201(self, api_client: APIClient, data_generator: DataGenerator):
        """POST /medidores - should create new medidor"""
        new_medidor = data_generator.generate_medidor()
        response = api_client.post(self.ENDPOINT, data=new_medidor)
        
        assert response.status_code in [200, 201]
        assert response.json()["serial"] == new_medidor["serial"]
    
    def test_update_entire_medidor_returns_200(self, api_client: APIClient, valid_medidor_id: int, data_generator: DataGenerator):
        """PUT /medidores/:id - should fully update medidor"""
        updated_medidor = data_generator.generate_medidor(include_id=True, custom_id=valid_medidor_id)
        response = api_client.put(self.ENDPOINT, valid_medidor_id, data=updated_medidor)
        
        assert response.status_code in [200, 201]
        assert response.json()["serial"] == updated_medidor["serial"]
    
    def test_partial_update_medidor_returns_200(self, api_client: APIClient, valid_medidor_id: int, data_generator: DataGenerator):
        """PATCH /medidores/:id - should partially update medidor"""
        partial_update = data_generator.generate_medidor_update()
        response = api_client.patch(self.ENDPOINT, valid_medidor_id, data=partial_update)
        
        assert response.status_code in [200, 201]
        # Verify the field was updated
        for key, value in partial_update.items():
            assert response.json()[key] == value
    
    def test_delete_medidor_returns_200(self, api_client: APIClient, valid_medidor_id: int):
        """DELETE /medidores/:id - should remove medidor"""
        response = api_client.delete(self.ENDPOINT, valid_medidor_id)
        
        assert response.status_code in [200, 204]
    
    def test_create_multiple_medidores(self, api_client: APIClient, data_generator: DataGenerator):
        """POST multiple medidores - should all succeed"""
        medidores = data_generator.generate_medidor_list(3)
        
        for medidor in medidores:
            response = api_client.post(self.ENDPOINT, data=medidor)
            assert response.status_code in [200, 201]
    
    def test_create_medidor_with_special_characters(self, api_client: APIClient, test_data: dict):
        """POST medidor with special characters in serial"""
        for special_char in test_data["special_characters"]:
            medidor = {
                "serial": special_char,
                "ubicacion": "Test Location",
                "activo": True
            }
            response = api_client.post(self.ENDPOINT, data=medidor)
            assert response.status_code in [200, 201]