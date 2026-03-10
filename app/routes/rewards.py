# app/routes/rewards.py
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.reward_engine import set_user_preferences, generate_rewards

router = APIRouter()

class PreferenceRequest(BaseModel):
    favorite_song: str
    favorite_movie: str
    favorite_food: str
    favorite_drink: str
    favorite_place: str

@router.post("/set-favorites")
def set_favorites(data: PreferenceRequest):
    set_user_preferences(
        song=data.favorite_song,
        movie=data.favorite_movie,
        food=data.favorite_food,
        drink=data.favorite_drink,
        place=data.favorite_place
    )

    return {"message": "Favorites saved successfully"}

@router.get("/get-rewards")
def get_rewards():
    rewards = generate_rewards()
    return {
        "message": "Here is your reward 🎉",
        "reward": rewards
    }