from pydantic import BaseModel

class SubmissionRequest(BaseModel):
    answer: str

