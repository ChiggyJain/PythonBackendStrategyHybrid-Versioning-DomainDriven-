from fastapi import FastAPI
from app.api.v1.users.routes import router as user_router
from app.api.v1.reports.routes import router as report_router

app = FastAPI(title="Async Backend – Strategy 3")

app.include_router(user_router, prefix="/api/v1")
app.include_router(report_router, prefix="/api/v1")