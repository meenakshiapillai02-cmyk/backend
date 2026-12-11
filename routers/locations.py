from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import UserLocation
from schemas import LocationUpdate

router = APIRouter(prefix="/locations", tags=["GPS Locations"])


@router.post("/update")
def update_location(payload: LocationUpdate, db: Session = Depends(get_db)):
    location = UserLocation(
        user_id=payload.user_id,
        latitude=payload.latitude,
        longitude=payload.longitude,
    )
    db.add(location)
    db.commit()
    db.refresh(location)
    return {
        "message": "Location received",
        "location_id": location.location_id,
        "latitude": location.latitude,
        "longitude": location.longitude,
    }
