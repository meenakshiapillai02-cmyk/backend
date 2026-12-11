from sqlalchemy.orm import Session
from models import NearbyShop
from utils.distance_calculator import distance_meters


def find_nearby_shops(db: Session, latitude: float, longitude: float, radius_m: int = 500, category: str | None = None):
    results = []
    for shop in db.query(NearbyShop).all():
        if category and shop.shop_category.lower() != category.lower():
            continue
        distance = distance_meters(latitude, longitude, shop.latitude, shop.longitude)
        if distance <= radius_m:
            results.append((shop, distance))
    return sorted(results, key=lambda pair: pair[1])
