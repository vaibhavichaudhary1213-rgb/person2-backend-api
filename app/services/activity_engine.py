def suggest_activity(emotion: str, intensity: int):
    emotion = emotion.lower()

    if intensity >= 4:
        return {
            "recommended_activity": "5-minute deep breathing",
            "description": "Slow breathing to calm your mind and body.",
            "follow_up_prompt": "Would you like to try this now?"
        }

    if emotion in ["sad", "low"]:
        return {
            "recommended_activity": "Write one kind thing about yourself",
            "description": "Self-kindness helps gently lift low moods.",
            "follow_up_prompt": "Shall we do this together?"
        }

    return {
        "recommended_activity": "3-minute gratitude pause",
        "description": "Notice three small things you’re grateful for.",
        "follow_up_prompt": "Want to give it a try?"
    }