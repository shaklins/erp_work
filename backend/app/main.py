from fastapi import FastAPI
from backend.app.config import settings
from backend.app.database import engine, Base
from backend.app.api.v1 import users, deals, tasks, comments

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Time Tracking System",
    description="System for tracking workers' time on projects",
    version="0.1.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# Include API routers
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
app.include_router(deals.router, prefix="/api/v1/deals", tags=["deals"])
app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
app.include_router(comments.router, prefix="/api/v1/comments", tags=["comments"])

@app.get("/")
async def root():
    return {"message": "Time Tracking System API"}
