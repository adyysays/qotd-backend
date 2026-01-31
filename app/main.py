from fastapi import FastAPI
from app.routes import qotd, submission, stats

app = FastAPI(
    title="QOTD Backend",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

app.include_router(qotd.router, prefix="/api/qotd", tags=["QOTD"])
app.include_router(submission.router, prefix="/api/submit", tags=["Submission"])
app.include_router(stats.router, prefix="/api/stats", tags=["Stats"])

@app.get("/")
def root():
    return {
        "status": "success",
        "message": "QOTD Backend is running"
    }
