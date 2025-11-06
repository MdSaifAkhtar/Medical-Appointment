import httpx
import os

CALENDLY_BASE = "http://localhost:8000/api/calendly"  # mock

async def check_availability(date: str, appointment_type: str):
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{CALENDLY_BASE}/availability", params={"date": date, "appointment_type": appointment_type})
        resp.raise_for_status()
        return resp.json()
