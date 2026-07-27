import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic_settings import BaseSettings

from app.routes import router as auth_router
from app.routes.chat import router as chat_router
from app.routes.documents import router as doc_router


class AppSettings(BaseSettings):
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    log_level: str = "info"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = AppSettings()

app = FastAPI(
    title="AI Customer Support Chatbot API",
    description="RAG-powered customer support chatbot with PDF ingestion, JWT auth, and conversation memory.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(doc_router)


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "rag-chatbot"}


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        log_level=settings.log_level,
        reload=True,
    )