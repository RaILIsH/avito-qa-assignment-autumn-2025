import pytest
import requests
from helpers import validate_stats_structure

class TestAdsStatistics:
    """Тесты для статистики объявлений"""
    
    def test_get_stats_existing_ad_v1(self, base_url, created_ad):
        """Получение статистики по существующему объявлению через API v1"""
        ad_id = created_ad["id"]
        
        response = requests.get(f"{base_url}/api/1/statistic/{ad_id}")
        
        assert response.status_code == 200, f"Failed to get stats v1: {response.text}"
        
        stats = response.json()
        validate_stats_structure(stats)
    
    def test_get_stats_existing_ad_v2(self, base_url, created_ad):
        """Получение статистики по существующему объявлению через API v2"""
        ad_id = created_ad["id"]
        
        response = requests.get(f"{base_url}/api/2/statistic/{ad_id}")
        
        assert response.status_code == 200, f"Failed to get stats v2: {response.text}"
        
        stats = response.json()
        validate_stats_structure(stats)
    
    def test_get_stats_nonexistent_ad(self, base_url):
        """Получение статистики по несуществующему объявлению"""
        response = requests.get(f"{base_url}/api/1/statistic/nonexistent123")
        
        assert response.status_code == 404, f"Expected 404, got {response.status_code}"