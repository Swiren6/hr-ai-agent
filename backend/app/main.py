from fastapi import FastAPI, HTTPException,Depends
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import OperationalError
from fastapi.middleware.cors import CORSMiddleware
from app.auth import router as auth_router
from app.database import engine
from app.routes import router
from app.auth import get_current_user

app = FastAPI(title="HR AI Agent API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router, dependencies=[Depends(get_current_user)])
app.include_router(auth_router)



class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="hr-ai-agent",version="0.1.0")


@app.get("/health/db")
def health_db() -> dict[str, str]:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except OperationalError:
        raise HTTPException(status_code=503, detail="Base de données inaccessible")
    return {"database": "ok"}