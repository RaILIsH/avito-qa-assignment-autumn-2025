import random

def generate_unique_seller_id():
    """Генерирует уникальный sellerId в диапазоне 111111-999999"""
    return random.randint(111111, 999999)

def validate_ad_structure(ad_data):
    """Проверяет структуру объявления на наличие обязательных полей"""
    required_fields = ['id', 'sellerId', 'name', 'price', 'statistics', 'createdAt']
    for field in required_fields:
        assert field in ad_data, f"Missing required field: {field}"
    
    # Проверка типов
    assert isinstance(ad_data['id'], str), "id should be string"
    assert isinstance(ad_data['sellerId'], int), "sellerId should be integer"
    assert isinstance(ad_data['name'], str), "name should be string"
    assert isinstance(ad_data['price'], int), "price should be integer"
    assert isinstance(ad_data['createdAt'], str), "createdAt should be string"
    
    # Проверка структуры statistics
    stats = ad_data['statistics']
    assert isinstance(stats, dict), "statistics should be object"
    assert 'likes' in stats, "statistics should have likes"
    assert 'viewCount' in stats, "statistics should have viewCount"
    assert 'contacts' in stats, "statistics should have contacts"

def validate_stats_structure(stats_data):
    """Проверяет структуру статистики"""
    assert isinstance(stats_data, list), "Stats response should be a list"
    for stat_item in stats_data:
        assert 'likes' in stat_item, "Stats item should have likes"
        assert 'viewCount' in stat_item, "Stats item should have viewCount"
        assert 'contacts' in stat_item, "Stats item should have contacts"