from datetime import date

# temporary in-memory storage
habits = {}

def add_habit(name: str):
    if name in habits:
        return {"message": "Habit already exists"}

    habits[name] = {
        "streak": 0,
        "last_completed": None
    }
    return {"message": f"Habit '{name}' added successfully"}

def update_habit(name: str):
    today = date.today().isoformat()

    if name not in habits:
        return {"message": "Habit not found"}

    if habits[name]["last_completed"] != today:
        habits[name]["streak"] += 1
        habits[name]["last_completed"] = today

    return {
        "message": f"Habit '{name}' updated",
        "current_streak": habits[name]["streak"]
    }

def get_progress():
    return habits