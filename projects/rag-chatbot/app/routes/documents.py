import uuid

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status

from app.auth.jwt import get_current_user
from app.models.schemas import UploadResponse, HistoryResponse, HistoryItem
from app.services.rag import index_document, get_chat_history

router = APIRouter(tags=["Documents & History"])
ALLOWED_EXTENSIONS = {".pdf"}


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    user: dict = Depends(get_current_user),
):
    ext = file.filename.lower().rsplit(".", 1)[-1] if "." in file.filename else ""
    if f".{ext}" not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type .{ext} not allowed. Only PDF files are accepted.",
        )

    try:
        file_bytes = await file.read()
        if not file_bytes:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Empty file uploaded.",
            )
        chunks_created = index_document(file_bytes, file.filename)
        document_id = str(uuid.uuid4())
        return UploadResponse(
            message=f"Successfully indexed {file.filename}",
            filename=file.filename,
            chunks_created=chunks_created,
            document_id=document_id,
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Document processing failed: {str(e)}",
        )


@router.get("/history/{session_id}", response_model=HistoryResponse)
def get_history(session_id: str, user: dict = Depends(get_current_user)):
    messages = get_chat_history(session_id)
    history_items = [HistoryItem(**m) for m in messages]
    return HistoryResponse(session_id=session_id, messages=history_items)