from fastapi import APIRouter
from app.data.questions import questions

router = APIRouter()

@router.get("/")
def get_stats():
    q = questions[0]
    attempts = q["stats"]["attempts"]
    correct = q["stats"]["correct"]

    success_rate = 0 if attempts == 0 else round((correct / attempts) * 100, 2)

    return {
        "status": "success",
        "data": {
            "attempts": attempts,
            "correct": correct,
            "success_rate": f"{success_rate}%"
        }
    }

@router.get("/leaderboard")
def leaderboard():
    return {
        "status": "success",
        "data": [
            {"username": "alice", "score": 100, "time_taken": "2.1s"},
            {"username": "bob", "score": 90, "time_taken": "3.0s"},
            {"username": "charlie", "score": 80, "time_taken": "4.2s"}
        ]
    }
