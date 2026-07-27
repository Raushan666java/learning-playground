import os
import uuid
from datetime import datetime
from typing import List
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.models.schemas import (
    UploadResponse,
    AskRequest,
    AskResponse,
    SummarizeRequest,
    SummarizeResponse,
    DocumentInfo,
    DocumentType,
)
from app.services.parser import DocumentParser
from app.services.embedder import EmbeddingService
from app.services.llm import LLMService

router = APIRouter(prefix="/documents", tags=["documents"])

parser = DocumentParser()
embedder = EmbeddingService()
llm = LLMService()

MAX_FILE_SIZE = 50 * 1024 * 1024
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".pptx", ".txt"}


def _validate_file(filename: str, file_bytes: bytes):
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext}'. Allowed: {', '.join(ALLOWED_EXTENSIONS)}",
        )
    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size is {MAX_FILE_SIZE // (1024*1024)}MB",
        )


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    chunk_size: int = Form(default=1000, ge=100, le=5000),
    chunk_overlap: int = Form(default=200, ge=0, le=1000),
    chunk_strategy: str = Form(default="recursive"),
):
    file_bytes = await file.read()
    _validate_file(file.filename, file_bytes)

    document_id = str(uuid.uuid4())

    try:
        chunks, page_count = parser.parse_to_chunks(
            file.filename, file_bytes,
            chunk_size=chunk_size, overlap=chunk_overlap,
        )
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Failed to parse document: {str(e)}")

    if not chunks:
        raise HTTPException(status_code=422, detail="No text content could be extracted from the document")

    try:
        chunk_count = embedder.index_document(
            document_id=document_id,
            filename=file.filename,
            chunks=chunks,
            metadata={"page_count": page_count, "chunk_strategy": chunk_strategy},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to index document: {str(e)}")

    doc_type = parser.detect_type(file.filename)

    return UploadResponse(
        document_id=document_id,
        filename=file.filename,
        document_type=doc_type,
        page_count=page_count,
        chunk_count=chunk_count,
        status="indexed",
        message=f"Document processed: {chunk_count} chunks indexed",
    )


@router.post("/ask", response_model=AskResponse)
async def ask_question(request: AskRequest):
    try:
        citations = embedder.search(
            query=request.question,
            document_id=request.document_id,
            top_k=request.top_k,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")

    if not citations:
        return AskResponse(
            question=request.question,
            answer="No relevant information found in the document for this question.",
            citations=[],
            processing_time_ms=0,
        )

    try:
        response = llm.answer_question(request.question, citations)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate answer: {str(e)}")

    return response


@router.post("/summarize", response_model=SummarizeResponse)
async def summarize_document(request: SummarizeRequest):
    try:
        full_text = embedder.get_full_text(request.document_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve document text: {str(e)}")

    if not full_text:
        raise HTTPException(status_code=404, detail="Document not found or has no text content")

    try:
        summary, bullet_points = llm.summarize(
            text=full_text,
            max_length=request.max_length,
            include_bullet_points=request.include_bullet_points,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to summarize: {str(e)}")

    docs = embedder.list_documents()
    filename = "unknown"
    for d in docs:
        if d["document_id"] == request.document_id:
            filename = d["filename"]
            break

    return SummarizeResponse(
        document_id=request.document_id,
        filename=filename,
        summary=summary,
        bullet_points=bullet_points,
        word_count=len(summary.split()),
    )


@router.get("/", response_model=List[DocumentInfo])
async def list_documents():
    try:
        docs = embedder.list_documents()
        results = []
        for d in docs:
            chunks = embedder.get_document_chunks(d["document_id"])
            results.append(DocumentInfo(
                document_id=d["document_id"],
                filename=d["filename"],
                document_type=parser.detect_type(d["filename"]),
                chunk_count=len(chunks),
                created_at=datetime.fromisoformat(d["created_at"]) if d.get("created_at") else datetime.utcnow(),
                size_bytes=0,
            ))
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{document_id}", response_model=DocumentInfo)
async def get_document(document_id: str):
    chunks = embedder.get_document_chunks(document_id)
    if not chunks:
        raise HTTPException(status_code=404, detail="Document not found")

    meta = chunks[0]["metadata"] if chunks else {}
    filename = meta.get("filename", "unknown")

    return DocumentInfo(
        document_id=document_id,
        filename=filename,
        document_type=parser.detect_type(filename),
        chunk_count=len(chunks),
        created_at=datetime.fromisoformat(meta.get("created_at", "")) if meta.get("created_at") else datetime.utcnow(),
        size_bytes=0,
    )


@router.delete("/{document_id}")
async def delete_document(document_id: str):
    count = embedder.delete_document(document_id)
    if count == 0:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"message": f"Document {document_id} deleted", "chunks_removed": count}
