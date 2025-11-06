 Medical Appointment Scheduling Agent

Run the Backend
uvicorn backend.main:app --reload --port 8000


🧩 API Endpoints
🔹 1. /api/chat 


{
  "user_id": "12345",
  "message": "I want to book a general consultation tomorrow afternoon",
  "context": {
    "last_intent": "schedule_appointment",
    "preferred_time": "afternoon"
  }
}


🔹 2. /api/calendly/availability → Check Available Slots

Query Params:

date = 2025-11-07
appointment_type = consultation



🔹 3. /api/calendly/book → Book Appointment


{
  "appointment_type": "consultation",
  "date": "2025-11-07",
  "start_time": "2025-11-07T10:00:00",
  "patient": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-0100"
  },
  "reason": "Headache and fatigue"
}


