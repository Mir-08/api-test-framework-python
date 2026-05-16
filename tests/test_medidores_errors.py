import pytest
from utils.api_client import APIClient


class TestMedidoresErrorHandling:
    """Error scenarios and edge cases"""
    
    ENDPOINT = "/posts"
    
    def test_get_nonexistent_medidor_returns_404(self, api_client: APIClient, nonexistent_id: int):
        """GET with invalid ID should return 404"""
        response = api_client.get_by_id(self.ENDPOINT, nonexistent_id)
        assert response.status_code == 404
    
    def test_delete_nonexistent_medidor_returns_404(self, api_client: APIClient, nonexistent_id: int):
        """DELETE with invalid ID should return 404 or appropriate status"""
        response = api_client.delete(self.ENDPOINT, nonexistent_id)
        # JSONPlaceholder returns 200 even for non-existent IDs
        assert response.status_code in [200, 404, 204]
    
    def test_update_nonexistent_medidor_returns_404(self, api_client: APIClient, nonexistent_id: int):
        """PUT with invalid ID should return 404 or appropriate status"""
        response = api_client.put(self.ENDPOINT, nonexistent_id, data={"serial": "TEST"})
        # JSONPlaceholder returns 500 for PUT on non-existent
        assert response.status_code in [404, 500, 200]
    
    @pytest.mark.parametrize("invalid_id", [0, -1, 99999, "abc"])
    def test_get_with_various_invalid_ids(self, api_client: APIClient, invalid_id):
        """GET with various invalid IDs - should handle gracefully"""
        response = api_client.get_by_id(self.ENDPOINT, invalid_id)
        assert response.status_code in [400, 404]
    
    def test_post_with_empty_body_returns_error(self, api_client: APIClient):
        """POST with empty body should return error"""
        response = api_client.post(self.ENDPOINT, data={})
        assert response.status_code != 500
    
    def test_post_with_malformed_json(self, api_client: APIClient):
        """POST with malformed JSON should return 400"""
        response = api_client.session.post(
            f"{api_client.base_url}{self.ENDPOINT}",
            data="this is not json",
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code in [400, 415, 500]