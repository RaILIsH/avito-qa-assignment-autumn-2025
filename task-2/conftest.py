import pytest
import requests
import random

BASE_URL = "https://qa-internship.avito.com"

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def unique_seller_id():
    """Генерирует уникальный sellerId в диапазоне 111111-999999"""
    return random.randint(111111, 999999)

@pytest.fixture
def create_ad_data(unique_seller_id):
    """Возвращает валидные данные для создания объявления"""
    return {
        "sellerID": unique_seller_id,
        "name": "Test Advertisement",
        "price": 5000,
        "statistics": {
            "likes": 10,
            "viewCount": 100,
            "contacts": 5
        }
    }

@pytest.fixture
def created_ad(base_url, create_ad_data):
    """Фикстура создает объявление и возвращает его данные"""
    response = requests.post(f"{base_url}/api/1/item", json=create_ad_data)
    if response.status_code == 200:
        return response.json()
    else:
        pytest.fail(f"Failed to create ad for tests: {response.text}")