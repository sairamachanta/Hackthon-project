from fastapi import APIRouter
from app.schemas.ai import ChatRequest, ChatResponse
from app.services import ai_chat

router = APIRouter()

@router.post("/message", response_model=ChatResponse)
async def chat_message(request: ChatRequest):
    response = await ai_chat.generate_chat_response(request.message)
    return ChatResponse(response=response)
