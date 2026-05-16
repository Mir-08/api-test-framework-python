import pytest
import time
from concurrent.futures import ThreadPoolExecutor
from utils.api_client import APIClient


class TestMedidoresPerformance:
    """Performance and load testing"""
    
    ENDPOINT = "/posts"
    
    def test_response_time_under_threshold(self, api_client: APIClient, config: dict):
        """Single request should be fast"""
        start_time = time.time()
        response = api_client.get_by_id(self.ENDPOINT, 1)
        end_time = time.time()
        
        response_time_ms = (end_time - start_time) * 1000
        max_time_ms = config["performance"]["max_response_time_ms"]
        
        assert response.status_code == 200
        assert response_time_ms < max_time_ms, f"Response time {response_time_ms}ms exceeded {max_time_ms}ms"
    
    def test_concurrent_requests(self, api_client: APIClient):
        """Multiple concurrent requests should all succeed"""
        def make_request(id):
            return api_client.get_by_id(self.ENDPOINT, id)
        
        with ThreadPoolExecutor(max_workers=10) as executor:
            results = list(executor.map(make_request, range(1, 11)))
        
        for response in results:
            assert response.status_code == 200
    
    def test_bulk_sequential_requests(self, api_client: APIClient):
        """Sequential requests should maintain performance"""
        response_times = []
        
        for i in range(1, 21):
            start = time.time()
            response = api_client.get_by_id(self.ENDPOINT, i)
            end = time.time()
            response_times.append((end - start) * 1000)
            assert response.status_code == 200
        
        avg_response_time = sum(response_times) / len(response_times)
        assert avg_response_time < 1000, f"Avg response time {avg_response_time}ms exceeded 1000ms"