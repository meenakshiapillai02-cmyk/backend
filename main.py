from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from apscheduler.schedulers.background import BackgroundScheduler
from database import Base, engine
from routers import items, reminders, locations, shops, notifications
from services.reminder_scheduler import process_due_reminders

scheduler = BackgroundScheduler()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    if not scheduler.running:
        scheduler.add_job(process_due_reminders, "interval", seconds=15, id="reminder-check", replace_existing=True)
        scheduler.start()
    yield
    if scheduler.running:
        scheduler.shutdown(wait=False)


app = FastAPI(
    title="LocationLens AI Backend",
    description="Digital notebook with time-based and GPS-based reminders",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(items.router)
app.include_router(reminders.router)
app.include_router(locations.router)
app.include_router(shops.router)
app.include_router(notifications.router)


@app.get("/")
def home():
    return FileResponse("frontend/index.html")

app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/health")
def health():
    return {"status": "ok"}
