import pytest
import requests
from helpers import validate_ad_structure
from test_data import INVALID_AD_DATA, BOUNDARY_PRICES

class TestAdsCreation:
    """Тесты для создания объявлений (POST /api/1/item)"""
    
    def test_create_ad_valid_data(self, base_url, create_ad_data):
        """Создание объявления с валидными данными"""
        response = requests.post(f"{base_url}/api/1/item", json=create_ad_data)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}. Response: {response.text}"
        
        response_data = response.json()
        validate_ad_structure(response_data)
        
        # Проверяем, что данные соответствуют отправленным
        assert response_data["sellerId"] == create_ad_data["sellerID"]
        assert response_data["name"] == create_ad_data["name"]
        assert response_data["price"] == create_ad_data["price"]
    
    @pytest.mark.parametrize("invalid_data,description", INVALID_AD_DATA)
    def test_create_ad_invalid_data(self, base_url, invalid_data, description):
        """Попытка создания объявления с невалидными данными"""
        response = requests.post(f"{base_url}/api/1/item", json=invalid_data)
        
        # Ожидаем 400 Bad Request для невалидных данных
        assert response.status_code == 400, (
            f"Expected 400 for {description}, got {response.status_code}. "
            f"Data: {invalid_data}, Response: {response.text}"
        )
    
    @pytest.mark.parametrize("price,description", BOUNDARY_PRICES)
    def test_create_ad_boundary_prices(self, base_url, unique_seller_id, price, description):
        """Создание объявления с граничными значениями цены"""
        ad_data = {
            "sellerID": unique_seller_id,
            "name": f"Test Ad - {description}",
            "price": price
        }
        
        response = requests.post(f"{base_url}/api/1/item", json=ad_data)
        assert response.status_code == 200, f"Failed to create ad with {description}: {response.text}"

class TestAdsRetrieval:
    """Тесты для получения объявлений"""
    
    def test_get_ad_by_id(self, base_url, created_ad):
        """Получение объявления по ID"""
        ad_id = created_ad["id"]
        
        response = requests.get(f"{base_url}/api/1/item/{ad_id}")
        
        assert response.status_code == 200, f"Failed to get ad: {response.text}"
        
        ads_list = response.json()
        assert isinstance(ads_list, list), "Response should be a list"
        assert len(ads_list) > 0, "List should not be empty"
        
        ad_data = ads_list[0]
        validate_ad_structure(ad_data)
        assert ad_data["id"] == ad_id
    
    def test_get_nonexistent_ad(self, base_url):
        """Попытка получения несуществующего объявления"""
        response = requests.get(f"{base_url}/api/1/item/nonexistent123")
        
        # Ожидаем 404 для несуществующего ID
        assert response.status_code == 404, f"Expected 404, got {response.status_code}"
    
    def test_get_ads_by_seller(self, base_url, unique_seller_id):
        """Получение всех объявлений продавца"""
        # Создаем два объявления для одного продавца
        ad_data = {
            "sellerID": unique_seller_id,
            "name": "First Test Ad",
            "price": 1000
        }
        requests.post(f"{base_url}/api/1/item", json=ad_data)
        
        ad_data["name"] = "Second Test Ad"
        requests.post(f"{base_url}/api/1/item", json=ad_data)
        
        # Получаем объявления продавца
        response = requests.get(f"{base_url}/api/1/{unique_seller_id}/item")
        
        assert response.status_code == 200, f"Failed to get seller ads: {response.text}"
        
        ads_list = response.json()
        assert isinstance(ads_list, list), "Response should be a list"
        assert len(ads_list) == 2, f"Expected 2 ads, got {len(ads_list)}"
        
        # Проверяем, что все объявления принадлежат правильному продавцу
        for ad in ads_list:
            validate_ad_structure(ad)
            assert ad["sellerId"] == unique_seller_id, "All ads should have correct sellerId"
    
    def test_get_ads_empty_seller(self, base_url, unique_seller_id):
        """Получение объявлений продавца без объявлений"""
        response = requests.get(f"{base_url}/api/1/{unique_seller_id}/item")
        
        assert response.status_code == 200, f"Failed to get empty seller ads: {response.text}"
        
        ads_list = response.json()
        assert ads_list == [], "Response should be empty list for seller without ads"