from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, ConfigDict, Field


class ItemCreate(BaseModel):
    item_name: str = Field(min_length=1, max_length=200)
    description: Optional[str] = None
    user_id: Optional[int] = None


class ItemUpdate(BaseModel):
    item_name: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = None


class ItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    item_id: int
    user_id: Optional[int]
    item_name: str
    category: str
    description: Optional[str]
    created_at: datetime


class ReminderCreate(BaseModel):
    item_id: int
    reminder_time: Optional[datetime] = None
    reminder_type: Literal["time", "location", "both"] = "location"
    notification_preference: Literal["message", "beep", "message_beep", "friendly_message_beep"] = "message_beep"


class ReminderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    reminder_id: int
    item_id: int
    reminder_time: Optional[datetime]
    reminder_type: str
    notification_preference: str
    status: str
    first_notification_sent: bool
    followup_sent: bool
    scheduled_notification_sent: bool


class LocationUpdate(BaseModel):
    user_id: Optional[int] = None
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class ShopCreate(BaseModel):
    shop_name: str
    shop_category: str
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    address: Optional[str] = None


class NotificationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    notification_id: int
    reminder_id: Optional[int]
    item_id: Optional[int]
    message: str
    notification_kind: str
    preference: str
    created_at: datetime
    acknowledged: bool
