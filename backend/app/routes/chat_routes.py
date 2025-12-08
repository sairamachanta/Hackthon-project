from fastapi import APIRouter
from pydantic import BaseModel
from app.utils.package_advisor import advisor_chat
from typing import List, Dict, Any

router = APIRouter()

class ChatRequest(BaseModel):
    query: str
    department: str
    history: List[Dict[str, Any]] = [] # [{"role": "user", "parts": ["msg"]}, ...]

@router.post("/package-advisor")
async def package_advisor_chat(request: ChatRequest):
    response_text = await advisor_chat(request.query, request.department, request.history)
    return {"response": response_text}
