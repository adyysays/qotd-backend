from fastapi import APIRouter
from app.data.questions import questions
from app.models.schemas import SubmissionRequest
from app.utils.evaluator import evaluate_submission
import time

router = APIRouter()

@router.post("/")
def submit_answer(payload: SubmissionRequest):
    question = questions[0]
    question["stats"]["attempts"] += 1

    start_time = time.time()

    evaluation = evaluate_submission(
        payload.answer,
        question["test_cases"]
    )

    time_taken = round(time.time() - start_time, 4)

    if evaluation["status"] == "correct":
        question["stats"]["correct"] += 1

    return {
        "status": "success",
        "data": {
            "result": evaluation["status"],
            "passed_test_cases": f'{evaluation["passed"]}/{evaluation["total"]}',
            "time_taken_seconds": time_taken
        },
        "message": "Submission evaluated successfully"
    }
