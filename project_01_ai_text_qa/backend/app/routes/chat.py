from fastapi import APIRouter
from app.schemas.chat_request import ChatRequest
from app.schemas.chat_response import ChatResponse
from app.services.gemini_service import generate_response

router = APIRouter()


@router.post("/ask",response_model = ChatResponse)
def ask_question(request: ChatRequest):
    
    response = generate_response(request.question)
    
    return ChatResponse(
        question=request.question,
        answer=response
    )
