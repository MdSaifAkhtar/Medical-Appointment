from fastapi import FastAPI
from backend.api import chat, calendly_integration

app = FastAPI(title="Medical Scheduling Agent")

app.include_router(chat.router, prefix="/api/chat")
app.include_router(calendly_integration.router, prefix="/api/calendly")

@app.get("/")
async def root():
    return {"message": "Appointment Scheduling Agent API"}
