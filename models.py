from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from database import Base


def utc_now():
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now)


class NotebookItem(Base):
    __tablename__ = "notebook_items"
    item_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=True, index=True)
    item_name = Column(String(200), nullable=False, index=True)
    category = Column(String(80), nullable=False, default="other")
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    reminders = relationship("Reminder", back_populates="item", cascade="all, delete-orphan")


class Reminder(Base):
    __tablename__ = "reminders"
    reminder_id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("notebook_items.item_id"), nullable=False, index=True)
    reminder_time = Column(DateTime(timezone=True), nullable=True, index=True)
    reminder_type = Column(String(20), nullable=False, default="location")
    notification_preference = Column(String(30), nullable=False, default="message_beep")
    status = Column(String(20), nullable=False, default="pending", index=True)
    first_notification_sent = Column(Boolean, default=False)
    first_notification_at = Column(DateTime(timezone=True), nullable=True)
    followup_sent = Column(Boolean, default=False)
    scheduled_notification_sent = Column(Boolean, default=False)
    snoozed_until = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    item = relationship("NotebookItem", back_populates="reminders")


class UserLocation(Base):
    __tablename__ = "user_locations"
    location_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=True, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now)


class NearbyShop(Base):
    __tablename__ = "nearby_shops"
    shop_id = Column(Integer, primary_key=True, index=True)
    shop_name = Column(String(200), nullable=False)
    shop_category = Column(String(80), nullable=False, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    address = Column(String(500), nullable=True)


class Notification(Base):
    __tablename__ = "notifications"
    notification_id = Column(Integer, primary_key=True, index=True)
    reminder_id = Column(Integer, ForeignKey("reminders.reminder_id"), nullable=True, index=True)
    item_id = Column(Integer, ForeignKey("notebook_items.item_id"), nullable=True)
    message = Column(Text, nullable=False)
    notification_kind = Column(String(30), nullable=False)
    preference = Column(String(30), nullable=False, default="message_beep")
    created_at = Column(DateTime(timezone=True), default=utc_now)
    acknowledged = Column(Boolean, default=False)
