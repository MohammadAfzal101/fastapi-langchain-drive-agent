from fastapi import APIRouter, HTTPException
from ..schemas.chat_schema import ChatRequest, ChatResponse
from ..agent.agent import get_agent_executor

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        executor = get_agent_executor()
        # In a real app, we would use thread_id to retrieve memory
        response = executor.invoke({"input": request.message})
        return ChatResponse(response=response["output"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
