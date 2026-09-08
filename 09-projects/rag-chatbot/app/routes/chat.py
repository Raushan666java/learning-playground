from fastapi import APIRouter, Depends, HTTPException, status

from app.auth.jwt import get_current_user
from app.models.schemas import (
    ChatRequest,
    ChatResponse,
    ChatResponseWithSources,
    SourceDocument,
)
from app.services.rag import answer_query

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("", response_model=ChatResponseWithSources)
def chat(request: ChatRequest, user: dict = Depends(get_current_user)):
    try:
        result = answer_query(
            query=request.query,
            session_id=request.session_id,
            top_k=request.top_k,
        )
        source_docs = [
            SourceDocument(**doc) for doc in result.get("source_documents", [])
        ]
        return ChatResponseWithSources(
            answer=result["answer"],
            sources=result.get("sources", []),
            session_id=result["session_id"],
            source_documents=source_docs,
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Chat processing failed: {str(e)}",
        )