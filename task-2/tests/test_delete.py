import pytest
import requests

class TestAdsDeletion:
    """Тесты для удаления объявлений (DELETE /api/2/item/{id})"""
    
    def test_delete_existing_ad(self, base_url, created_ad):
        """Удаление существующего объявления"""
        ad_id = created_ad["id"]
        
        # Удаляем объявление
        response = requests.delete(f"{base_url}/api/2/item/{ad_id}")
        
        # Ожидаем 200 для успешного удаления
        assert response.status_code == 200, f"Failed to delete ad: {response.text}"
        
        # Проверяем, что объявление действительно удалено
        get_response = requests.get(f"{base_url}/api/1/item/{ad_id}")
        assert get_response.status_code == 404, "Ad should not exist after deletion"
    
    def test_delete_nonexistent_ad(self, base_url):
        """Попытка удаления несуществующего объявления"""
        response = requests.delete(f"{base_url}/api/2/item/nonexistent123")
        
        assert response.status_code == 404, f"Expected 404, got {response.status_code}"