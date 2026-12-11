from sqlalchemy.orm import Session
from models import Notification, Reminder, NotebookItem


def create_notification(db: Session, reminder: Reminder, kind: str, message: str):
    item = db.query(NotebookItem).filter(NotebookItem.item_id == reminder.item_id).first()
    notification = Notification(
        reminder_id=reminder.reminder_id,
        item_id=reminder.item_id,
        message=message if item is None else message.replace("{item}", item.item_name),
        notification_kind=kind,
        preference=reminder.notification_preference,
    )
    db.add(notification)
    return notification
