from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Notification
from schemas import NotificationOut

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/", response_model=list[NotificationOut])
def list_notifications(unacknowledged_only: bool = False, db: Session = Depends(get_db)):
    query = db.query(Notification)
    if unacknowledged_only:
        query = query.filter(Notification.acknowledged.is_(False))
    return query.order_by(Notification.created_at.desc()).limit(100).all()


@router.post("/{notification_id}/acknowledge")
def acknowledge_notification(notification_id: int, db: Session = Depends(get_db)):
    notification = db.query(Notification).filter(Notification.notification_id == notification_id).first()
    if not notification:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Notification not found")
    notification.acknowledged = True
    db.commit()
    return {"message": "Notification acknowledged"}
