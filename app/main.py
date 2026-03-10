# app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from app.routes import activities, habits, rewards

# Import scheduler jobs
from app.scheduler.jobs import daily_mood_reminder, daily_activity_reminder

# APScheduler
from apscheduler.schedulers.background import BackgroundScheduler

# ✅ CREATE FASTAPI APP
app = FastAPI(title="Activity Engine Backend")

# ✅ ADD CORS MIDDLEWARE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins (change in production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ INCLUDE ROUTERS
app.include_router(activities.router, prefix="/activities", tags=["Activities"])
app.include_router(habits.router, prefix="/habits", tags=["Habits"])
app.include_router(rewards.router, prefix="/rewards", tags=["Rewards"])

# ✅ SCHEDULER SETUP
scheduler = BackgroundScheduler()

# Run reminder jobs every 30 seconds for testing (adjust in production)
scheduler.add_job(daily_mood_reminder, "interval", seconds=30)
scheduler.add_job(daily_activity_reminder, "interval", seconds=30)

# Start scheduler safely
scheduler.start()

# Optional: Shut down scheduler when app stops
@app.on_event("shutdown")
def shutdown_event():
    scheduler.shutdown()

# ✅ ROOT ENDPOINT
@app.get("/")
def root():
    return {"message": "Activity Engine Backend is running 🚀"}