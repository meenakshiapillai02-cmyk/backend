from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import NotebookItem, Reminder
from schemas import ReminderCreate, ReminderOut

router = APIRouter(prefix="/reminders", tags=["Reminders"])


@router.post("/", response_model=ReminderOut)
def create_reminder(payload: ReminderCreate, db: Session = Depends(get_db)):
    item = db.query(NotebookItem).filter(NotebookItem.item_id == payload.item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Notebook item not found")
    if payload.reminder_type in ("time", "both") and payload.reminder_time is None:
        raise HTTPException(status_code=400, detail="A reminder_time is required for time or both reminders")
    if payload.reminder_type == "location" and payload.reminder_time is not None:
        raise HTTPException(status_code=400, detail="For a location-only reminder, omit reminder_time")
    if payload.reminder_time and payload.reminder_time.tzinfo is None:
        raise HTTPException(status_code=400, detail="reminder_time must include a timezone offset")
    if payload.reminder_time and payload.reminder_time <= datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="reminder_time must be in the future")
    reminder = Reminder(**payload.model_dump())
    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    return reminder


@router.get("/", response_model=list[ReminderOut])
def list_reminders(db: Session = Depends(get_db)):
    return db.query(Reminder).order_by(Reminder.created_at.desc()).all()


@router.get("/{reminder_id}", response_model=ReminderOut)
def get_reminder(reminder_id: int, db: Session = Depends(get_db)):
    reminder = db.query(Reminder).filter(Reminder.reminder_id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return reminder


@router.post("/{reminder_id}/acknowledge", response_model=ReminderOut)
def acknowledge_reminder(reminder_id: int, db: Session = Depends(get_db)):
    reminder = db.query(Reminder).filter(Reminder.reminder_id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    if reminder.status not in ("completed",):
        reminder.status = "acknowledged"
    db.commit()
    db.refresh(reminder)
    return reminder


@router.post("/{reminder_id}/complete", response_model=ReminderOut)
def complete_reminder(reminder_id: int, db: Session = Depends(get_db)):
    reminder = db.query(Reminder).filter(Reminder.reminder_id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    reminder.status = "completed"
    db.commit()
    db.refresh(reminder)
    return reminder


@router.post("/{reminder_id}/snooze", response_model=ReminderOut)
def snooze_reminder(reminder_id: int, minutes: int = 10, db: Session = Depends(get_db)):
    if minutes < 1 or minutes > 1440:
        raise HTTPException(status_code=400, detail="minutes must be between 1 and 1440")
    reminder = db.query(Reminder).filter(Reminder.reminder_id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    reminder.status = "snoozed"
    reminder.snoozed_until = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    db.commit()
    db.refresh(reminder)
    return reminder
