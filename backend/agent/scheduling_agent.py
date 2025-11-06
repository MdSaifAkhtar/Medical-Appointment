import os, asyncio
from backend.api import calendly_integration
from backend.rag.faq_rag import FAQRetriever
from backend.tools.availability_tool import check_availability
from backend.tools.booking_tool import create_booking
from backend.agent.prompts import SYSTEM_PROMPT
from typing import Dict

class SchedulingAgent:
    def __init__(self, clinic_name="HealthCare Plus Clinic"):
        self.clinic_name = clinic_name
        self.faq = FAQRetriever()
        self.system_prompt = SYSTEM_PROMPT.format(clinic_name=self.clinic_name)

    async def handle_message(self, user_message: str, context: Dict):
        # Very simple flow: decide intent (faq vs scheduling)
        # Heuristics: presence of "book", "appointment", date/time => scheduling
        msg = user_message.lower()
        if any(k in msg for k in ["what", "how", "where", "insurance", "hours", "parking"]):
            answer = self.faq.answer(user_message)
            return {"type":"faq", "answer": answer}
        # Scheduling flow stub
        # Ask for reason/appointment type if missing
        state = context or {}
        if not state.get("appointment_type"):
            return {"type":"question", "question":"What's the reason for your visit? (This helps pick appointment type)"}
        # if have type and date pref, call availability tool
        if state.get("appointment_type") and state.get("date_pref"):
            slots = await check_availability(date=state["date_pref"], appointment_type=state["appointment_type"])
            # pick top 3 available
            avail = [s for s in slots["available_slots"] if s["available"]][:5]
            return {"type":"slots", "slots": avail}
        return {"type":"question", "question":"When would you like to come in? Do you prefer morning or afternoon, and any particular date?"}
