import httpx

CALENDLY_BASE = "http://localhost:8000/api/calendly"  # mock

async def create_booking(appointment_type, date, start_time, patient, reason):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{CALENDLY_BASE}/book", json={
            "appointment_type": appointment_type,
            "date": date,
            "start_time": start_time,
            "patient": patient,
            "reason": reason
        })
        resp.raise_for_status()
        return resp.json()
