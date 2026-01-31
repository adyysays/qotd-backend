from fastapi import APIRouter
from app.data.questions import questions

router = APIRouter()

@router.get("/")
def get_today_question():
    q = questions[0]
    return {
        "status": "success",
        "data": {
            "id": q["id"],
            "title": q["title"],
            "difficulty": q["difficulty"],
            "problem_statement": q["problem_statement"],
            "sample_input": q["sample_input"],
            "sample_output": q["sample_output"]
        }
    }

@router.get("/hint")
def get_hint():
    q = questions[0]
    return {
        "status": "success",
        "data": {
            "hint": q["hints"][0]
        }
    }
