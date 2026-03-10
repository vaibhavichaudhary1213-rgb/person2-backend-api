from app.services.reward_engine import generate_rewards
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.activity_engine import suggest_activity

router = APIRouter()

# --- Request models ---
class ActivityRequest(BaseModel):
    emotion: str
    intensity: int

class ActivityCompleteRequest(BaseModel):
    activity_name: str
    completed: bool = True

class ActivityStartRequest(BaseModel):  # New model for user-chosen duration
    activity_name: str
    chosen_duration_minutes: int


# --- Suggest endpoint (updated to include default duration) ---
@router.post("/suggest")
def suggest(data: ActivityRequest):
    # Call your existing suggest_activity to get activity name and description
    activity_info = suggest_activity(data.emotion, data.intensity)

    # Ensure default_duration_minutes is returned (default 5 if not provided by engine)
    if "default_duration_minutes" not in activity_info:
        activity_info["default_duration_minutes"] = 5

    return activity_info


# --- Start activity endpoint (new, to accept user-chosen duration) ---
@router.post("/start")
def start_activity(data: ActivityStartRequest):
    # Optional: you can log activity_name and chosen_duration_minutes in DB
    return {
        "success": True,
        "message": f"Activity '{data.activity_name}' started for {data.chosen_duration_minutes} minutes!"
    }


# --- Complete endpoint (unchanged except using updated reward logic) ---
@router.post("/complete")
def complete_activity(data: ActivityCompleteRequest):
    if not data.completed:
        return {"message": "Activity not completed yet", "reward_unlocked": False}

    rewards = generate_rewards()  # updated to match new code

    return {
        "message": f"Congratulations! You completed '{data.activity_name}' 🎉",
        "reward_unlocked": True,
        "rewards": rewards
    }