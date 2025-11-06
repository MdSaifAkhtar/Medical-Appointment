from pydantic import BaseModel, EmailStr
from typing import Optional

class ChatRequest(BaseModel):
    user_id: Optional[str]
    message: str
    context: Optional[dict] = None
