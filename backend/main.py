from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timezone
import os

app = FastAPI(
    title="ULTRA AI AGENT X",
    version="1.0.0",
    description="Unified Cloud AI Agent Backend (Brain, Developer, Security, Auto-Upgrade)"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class AgentCommand(BaseModel):
    message: str
    language: str = "auto"

@app.get("/")
def home():
    return {
        "app": "ULTRA AI AGENT X",
        "status": "online",
        "version": app.version,
        "modules": ["ai_brain", "ai_developer", "security_gate", "auto_upgrade"]
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "time": datetime.now(timezone.utc).isoformat()
    }

@app.post("/agent/command")
def agent_command(command: AgentCommand):
    api_key = os.getenv("GEMINI_API_KEY", "")
    return {
        "status": "received",
        "message": command.message,
        "language": command.language,
        "ai_engine": "gemini-connected" if api_key else "ready-for-gemini-key",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
