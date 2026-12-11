import os
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from database import SessionLocal
from models import Reminder
from services.notification_service import create_notification

load_dotenv()
FOLLOWUP_DELAY_MINUTES = int(os.getenv("FOLLOWUP_DELAY_MINUTES", "10"))


def process_due_reminders():
    """Create notification records for due time reminders.

    The frontend/mobile app reads these records and displays the message/sound.
    """
    db = SessionLocal()
    try:
        now = datetime.now(timezone.utc)
        reminders = db.query(Reminder).filter(
            Reminder.status.in_(["pending", "notified"]),
            Reminder.reminder_time.isnot(None),
            Reminder.reminder_type.in_(["time", "both"]),
        ).all()

        for reminder in reminders:
            scheduled = reminder.reminder_time
            if scheduled.tzinfo is None:
                scheduled = scheduled.replace(tzinfo=timezone.utc)
            first_due = scheduled - timedelta(minutes=20)

            if not reminder.first_notification_sent and first_due <= now < scheduled:
                create_notification(
                    db, reminder, "first",
                    "Friendly reminder: it's almost time to remember {item}!"
                )
                reminder.first_notification_sent = True
                reminder.first_notification_at = now
                reminder.status = "notified"

            elif (
                reminder.first_notification_sent
                and not reminder.followup_sent
                and reminder.first_notification_at is not None
                and now >= reminder.first_notification_at + timedelta(minutes=FOLLOWUP_DELAY_MINUTES)
                and now < scheduled
                and reminder.status == "notified"
            ):
                create_notification(
                    db, reminder, "followup",
                    "Just one more reminder: please remember {item}."
                )
                reminder.followup_sent = True

            if (
                now >= scheduled
                and not reminder.scheduled_notification_sent
                and reminder.status in ("pending", "notified")
            ):
                create_notification(
                    db, reminder, "scheduled",
                    "It's time! Please remember {item}."
                )
                reminder.scheduled_notification_sent = True
                reminder.status = "notified"

        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
