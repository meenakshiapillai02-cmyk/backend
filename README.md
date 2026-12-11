# LocationLens AI – Backend Starter

A runnable FastAPI backend starter for the LocationLens AI mini-project.

## Included features
- Digital notebook item CRUD APIs
- Basic keyword-based item categorization
- Time-based reminders: first notification 20 minutes before the scheduled time
- One follow-up notification if the user has not acknowledged the first notification
- Scheduled-time notification if the reminder is still pending
- GPS coordinate update API
- Nearby shop search from shops stored in the database
- Notification history API

**Important:** This is a backend starter. It records notification events in the database and exposes them through an API. The mobile/frontend app must poll or fetch notifications and display the message/play the beep. Actual push notifications and background GPS tracking require mobile-side permissions and a push-notification provider integration.

Nearby shop search uses shop records stored in this database. It does not guarantee that a shop stocks a particular product. Live OpenStreetMap/Overpass integration can be added later.

## 1. Requirements
- Python 3.10 or newer
- VS Code
- Internet connection for installing packages
- Optional: PostgreSQL

## 2. Open the backend folder
Open the `backend` folder in VS Code.

## 3. Create and activate a virtual environment (Windows PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 4. Install dependencies
```powershell
pip install -r requirements.txt
```

## 5. Configure environment
Copy `.env.example` to `.env`. The default SQLite database works without extra setup.
To use PostgreSQL, create a database named `locationlens`, then set DATABASE_URL in `.env`, for example:
```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/locationlens
```

## 6. Run the backend
From the `backend` folder:
```powershell
uvicorn main:app --reload
```

Open:
- API welcome page: http://127.0.0.1:8000/
- Interactive API testing: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## 7. Suggested first test
In Swagger (`/docs`), call `POST /items/` with:
```json
{
  "item_name": "Rice bag",
  "description": "Buy a 5 kg rice bag"
}
```
Then create a reminder with `POST /reminders/`:
```json
{
  "item_id": 1,
  "reminder_time": "2026-12-10T18:00:00+05:30",
  "reminder_type": "time",
  "notification_preference": "message_beep"
}
```
Use a future time when testing. The first notification is scheduled 20 minutes before the reminder time. If not acknowledged, one follow-up is scheduled 10 minutes after the first notification. If still pending, a scheduled-time notification is created at the reminder time.

For a location-only reminder, omit `reminder_time` and use:
```json
{
  "item_id": 1,
  "reminder_type": "location",
  "notification_preference": "message_beep"
}
```

## 8. Useful API endpoints
- `POST /items/`, `GET /items/`, `GET /items/{item_id}`, `PUT /items/{item_id}`, `DELETE /items/{item_id}`
- `POST /reminders/`, `GET /reminders/`, `GET /reminders/{reminder_id}`
- `POST /reminders/{reminder_id}/acknowledge`
- `POST /reminders/{reminder_id}/complete`
- `POST /reminders/{reminder_id}/snooze`
- `POST /locations/update`
- `POST /shops/` (add a shop record)
- `GET /shops/nearby?latitude=...&longitude=...&radius_m=500&category=grocery`
- `GET /notifications/`

## Reminder policy
- A time reminder sends a first notification 20 minutes before its scheduled time.
- If the user has not acknowledged it, one follow-up is sent 10 minutes after the first notification.
- At the scheduled time, a final scheduled-time notification is sent only if the reminder remains pending.
- Acknowledging or completing the reminder stops later notifications.
- The follow-up delay is configurable with `FOLLOWUP_DELAY_MINUTES` in `.env`.

## Notes
- All timestamps should include a timezone offset. The example uses India Standard Time (+05:30).
- The scheduler runs while the backend process is running. For a production mobile app, use a persistent job queue/push provider and platform-supported notification scheduling.
- The current categorizer is a simple baseline, not a trained ML model.
