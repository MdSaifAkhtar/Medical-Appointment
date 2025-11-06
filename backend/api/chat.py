from fastapi import APIRouter
from backend.models.schemas import ChatRequest
from backend.agent.scheduling_agent import SchedulingAgent

router = APIRouter()
agent = SchedulingAgent()

@router.post("/message")
async def message(req: ChatRequest):
    # naive: maintain small context inside request
    res = await agent.handle_message(req.message, req.context or {})
    return {"response": res}
