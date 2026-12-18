from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="HR AI Agent API")


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="hr-ai-agent",version="0.1.0")


