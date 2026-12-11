from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models import NearbyShop
from schemas import ShopCreate
from utils.distance_calculator import distance_meters

router = APIRouter(prefix="/shops", tags=["Nearby Shops"])


@router.post("/")
def add_shop(payload: ShopCreate, db: Session = Depends(get_db)):
    shop = NearbyShop(**payload.model_dump())
    db.add(shop)
    db.commit()
    db.refresh(shop)
    return {"message": "Shop added", "shop_id": shop.shop_id}


@router.get("/nearby")
def nearby_shops(
    latitude: float = Query(ge=-90, le=90),
    longitude: float = Query(ge=-180, le=180),
    radius_m: int = Query(default=500, ge=50, le=10000),
    category: str | None = None,
    db: Session = Depends(get_db),
):
    shops = db.query(NearbyShop).all()
    matches = []
    for shop in shops:
        if category and shop.shop_category.lower() != category.lower():
            continue
        distance = distance_meters(latitude, longitude, shop.latitude, shop.longitude)
        if distance <= radius_m:
            matches.append({
                "shop_id": shop.shop_id,
                "shop_name": shop.shop_name,
                "shop_category": shop.shop_category,
                "address": shop.address,
                "distance_meters": round(distance, 1),
            })
    matches.sort(key=lambda x: x["distance_meters"])
    return {"count": len(matches), "shops": matches}
