# Валидные данные для создания объявлений
def get_valid_ad_data(seller_id):
    return {
        "sellerID": seller_id,
        "name": "Test Advertisement",
        "price": 1000,
        "statistics": {
            "likes": 10,
            "viewCount": 100,
            "contacts": 5
        }
    }

# Невалидные данные для негативных тестов
INVALID_AD_DATA = [
    # (data, description)
    ({"name": "No Seller ID", "price": 1000}, "Missing sellerID"),
    ({"sellerID": 123456, "price": 1000}, "Missing name"),
    ({"sellerID": 123456, "name": "No Price"}, "Missing price"),
    ({"sellerID": "invalid", "name": "Test", "price": 1000}, "String sellerID"),
    ({"sellerID": 123456, "name": "Test", "price": -100}, "Negative price"),
    ({"sellerID": 123456, "name": "Test", "price": "thousand"}, "String price"),
]

# Граничные значения для price
BOUNDARY_PRICES = [
    (0, "Zero price"),
    (1, "Minimum positive price"),
    (999999999, "Large price"),
]