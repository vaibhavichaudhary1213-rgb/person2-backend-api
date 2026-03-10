from fastapi import APIRouter
from pydantic import BaseModel
from app.services.habit_engine import add_habit, update_habit, get_progress

router = APIRouter()

class HabitRequest(BaseModel):
    name: str

@router.post("/add")
def add(data: HabitRequest):
    return add_habit(data.name)

@router.post("/update")
def update(data: HabitRequest):
    return update_habit(data.name)

@router.get("/progress")
def progress():
    return get_progress()