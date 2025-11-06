from fastapi import APIRouter, Query
from pydantic import BaseModel
from datetime import datetime, timedelta, time
from typing import List
import uuid

router = APIRouter()

# Simple in-memory mock schedule
MOCK_DOCTOR_SCHEDULE = {
    "working_hours": {"start": "09:00", "end": "17:00"},
    "appointments": []  # list of dicts with start,end,appointment_type
}

def time_range_for_date(date_str, duration_minutes=30):
    d = datetime.fromisoformat(date_str).date()
    start = datetime.combine(d, time.fromisoformat(MOCK_DOCTOR_SCHEDULE["working_hours"]["start"]))
    end = datetime.combine(d, time.fromisoformat(MOCK_DOCTOR_SCHEDULE["working_hours"]["end"]))
    slots = []
    cur = start
    while cur + timedelta(minutes=duration_minutes) <= end:
        slots.append({
            "start_time": cur.isoformat(),
            "end_time": (cur + timedelta(minutes=duration_minutes)).isoformat(),
            "available": True
        })
        cur += timedelta(minutes=15)  # 15min granularity
    # mark booked ones false
    for appt in MOCK_DOCTOR_SCHEDULE["appointments"]:
        for s in slots:
            if not (s["end_time"] <= appt["start_time"] or s["start_time"] >= appt["end_time"]):
                s["available"] = False
    return slots

@router.get("/availability")
async def availability(date: str, appointment_type: str = Query("consultation")):
    durations = {"consultation":30, "followup":15, "physical":45, "specialist":60}
    dmin = durations.get(appointment_type, 30)
    slots = time_range_for_date(date, duration_minutes=dmin)
    return {"date": date, "available_slots": slots}

class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: dict
    reason: str

@router.post("/book")
async def book(req: BookingRequest):
    booking_id = f"APPT-{uuid.uuid4().hex[:8]}"
    # naive store
    MOCK_DOCTOR_SCHEDULE["appointments"].append({
        "start_time": req.start_time,
        "end_time": (datetime.fromisoformat(req.start_time) + {
            "consultation": timedelta(minutes=30),
            "followup": timedelta(minutes=15),
            "physical": timedelta(minutes=45),
            "specialist": timedelta(minutes=60)
        }[req.appointment_type]).isoformat(),
        "patient": req.patient,
        "reason": req.reason
    })
    return {"booking_id": booking_id, "status": "confirmed", "confirmation_code": booking_id[-6:]}
